"""
api/chat.py
FastAPI route handlers for:
  POST /chat  — main query processing pipeline
  GET  /history — retrieve past interactions from SQLite

This is the orchestration layer that coordinates all agents in sequence.
"""

from fastapi import APIRouter, HTTPException
from schemas.chat_schema import ChatRequest, ChatResponse, HistoryRecord
from typing import List

# Agent imports
from agents.rpi_sensor_agent import RpiSensorAgent
from agents.soil_agent import SoilHealthAgent
from agents.weather_agent import WeatherAgent
from agents.aggregator_agent import DataAggregatorAgent
from agents.farmer_advisor_agent import FarmerAdvisorAgent

# Memory
from memory.database import save_sensor_reading, save_chat_interaction, get_recent_history

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    POST /api/chat
    
    Main pipeline:
    1. Fetch live sensor data from Raspberry Pi
    2. Save sensor data to SQLite
    3. Run RpiSensorAgent → SoilHealthAgent → WeatherAgent
    4. Aggregate results via DataAggregatorAgent
    5. FarmerAdvisorAgent (Phi) generates final advice
    6. Save full interaction to SQLite
    7. Return structured response
    """
    user_query = request.user_query.strip()
    if not user_query:
        raise HTTPException(status_code=400, detail="user_query cannot be empty.")

    # ── STEP 1 & 2: Fetch sensor data and save to memory ──────────────────────
    sensor_agent = RpiSensorAgent()
    try:
        sensor_result = sensor_agent.run()
    except (ConnectionError, TimeoutError, RuntimeError) as e:
        raise HTTPException(
            status_code=503,
            detail=f"Failed to fetch sensor data from Raspberry Pi: {str(e)}"
        )

    # Persist sensor snapshot to SQLite for historical analysis
    save_sensor_reading(sensor_result["sensor_data"])

    # ── STEP 3: Domain-specific agents ────────────────────────────────────────
    # SoilHealthAgent — analyzes NPK, pH, moisture
    soil_agent = SoilHealthAgent()
    soil_result = soil_agent.run(sensor_result["sensor_data"])

    # WeatherAgent — analyzes temperature and humidity
    weather_agent = WeatherAgent()
    weather_result = weather_agent.run(sensor_result["sensor_data"])

    # ── STEP 4: Aggregate all insights ────────────────────────────────────────
    aggregator = DataAggregatorAgent()
    aggregated = aggregator.run(
        sensor_result=sensor_result,
        soil_result=soil_result,
        weather_result=weather_result
    )

    # ── STEP 5: Final recommendation from FarmerAdvisorAgent (Phi) ───────────
    advisor = FarmerAdvisorAgent()
    advisor_result = advisor.run(
        user_query=user_query,
        aggregated_context=aggregated
    )

    # ── STEP 6: Persist full interaction to memory ────────────────────────────
    agent_outputs = {
        "sensor": sensor_result.get("summary"),
        "soil": soil_result.get("analysis"),
        "soil_issues": soil_result.get("detected_issues"),
        "weather": weather_result.get("analysis"),
        "weather_alerts": weather_result.get("weather_alerts"),
    }

    save_chat_interaction(
        user_query=user_query,
        final_answer=advisor_result["final_answer"],
        reasoning_summary=advisor_result["reasoning_summary"],
        confidence_level=advisor_result["confidence_level"],
        sensor_data=sensor_result["sensor_data"],
        agent_outputs=agent_outputs
    )

    # ── STEP 7: Return structured API response ────────────────────────────────
    agents_used = aggregated["agents_used"] + [advisor_result["agent_name"]]

    return ChatResponse(
        user_query=user_query,
        final_answer=advisor_result["final_answer"],
        agents_used=agents_used,
        reasoning_summary=advisor_result["reasoning_summary"],
        confidence_level=advisor_result["confidence_level"]
    )


@router.get("/history", response_model=List[HistoryRecord])
async def get_history(limit: int = 10):
    """
    GET /api/history
    
    Returns the most recent chat interactions stored in SQLite.
    Useful for reviewing past recommendations and sensor trends.

    Query param: limit (default 10, max suggested 50)
    """
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 100.")

    records = get_recent_history(limit=limit)
    return [HistoryRecord(**record) for record in records]
