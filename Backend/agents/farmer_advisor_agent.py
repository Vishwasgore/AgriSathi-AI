"""
agents/farmer_advisor_agent.py
FarmerAdvisorAgent — The final reasoning agent.
Uses the Phi model (stronger reasoning) to:
- Interpret user query in context of all agent insights
- Pull in historical memory from SQLite
- Generate final actionable advice with explanation and confidence level
"""

import re
from models.phi_client import query_phi
from utils.prompt_templates import farmer_advisor_prompt
from memory.database import get_recent_sensor_readings, get_recent_history


class FarmerAdvisorAgent:
    """
    The master agent. Uses Phi for high-quality, reasoned final recommendations.

    Inputs:
        - user_query: Farmer's original question
        - aggregated_context: Dict from DataAggregatorAgent

    Outputs:
        - final_answer: Detailed recommendation text
        - reasoning_summary: Brief explanation of how the answer was derived
        - confidence_level: "high", "medium", or "low"
    """

    def __init__(self):
        self.agent_name = "FarmerAdvisorAgent"

    def build_historical_context(self) -> str:
        """
        Retrieves last 3 sensor readings and last 3 chat interactions from SQLite.
        Summarizes them as a brief text block for the Phi prompt.
        This gives Phi awareness of recent farm trends.
        """
        context_lines = []

        # Recent sensor readings (for trend awareness)
        recent_sensors = get_recent_sensor_readings(limit=3)
        if recent_sensors:
            context_lines.append("Recent sensor readings:")
            for reading in recent_sensors:
                context_lines.append(
                    f"  [{reading.get('timestamp', 'N/A')}] "
                    f"Temp={reading.get('temperature_celsius')}°C, "
                    f"Humidity={reading.get('humidity_percent')}%, "
                    f"Soil Moisture={reading.get('soil_moisture_percent')}%, "
                    f"pH={reading.get('ph')}, "
                    f"N={reading.get('nitrogen')}, P={reading.get('phosphorus')}, K={reading.get('potassium')}"
                )

        # Recent chat questions (to understand what advice was already given)
        recent_chats = get_recent_history(limit=3)
        if recent_chats:
            context_lines.append("\nRecent farmer questions & advice:")
            for chat in recent_chats:
                context_lines.append(
                    f"  Q: {chat.get('user_query')}\n"
                    f"  A (summary): {chat.get('final_answer', '')[:200]}..."
                )

        if not context_lines:
            return "No historical data available yet. This is the first interaction."

        return "\n".join(context_lines)

    def extract_confidence(self, phi_response: str) -> str:
        """
        Parses the Phi response text to extract the confidence level.
        Looks for patterns like [HIGH], [MEDIUM], [LOW] in the response.
        Defaults to 'medium' if not found.
        """
        text_upper = phi_response.upper()

        # Search for confidence keywords in the expected format
        if "[HIGH]" in text_upper or "CONFIDENCE: HIGH" in text_upper:
            return "high"
        elif "[LOW]" in text_upper or "CONFIDENCE: LOW" in text_upper:
            return "low"
        elif "[MEDIUM]" in text_upper or "CONFIDENCE: MEDIUM" in text_upper:
            return "medium"

        # Fallback: use urgency from aggregated context
        return "medium"

    def extract_reasoning_summary(self, phi_response: str) -> str:
        """
        Extracts a brief reasoning summary from Phi's full response.
        Takes the first 2 sentences as the summary.
        """
        sentences = re.split(r'(?<=[.!?])\s+', phi_response.strip())
        summary_sentences = sentences[:2]
        return " ".join(summary_sentences) if summary_sentences else phi_response[:300]

    def run(self, user_query: str, aggregated_context: dict) -> dict:
        """
        Main entry point for the FarmerAdvisorAgent.

        Args:
            user_query: The farmer's original question.
            aggregated_context: Structured dict from DataAggregatorAgent.

        Returns:
            Dict with final_answer, reasoning_summary, confidence_level, agent_name.
        """
        # Step 1: Build historical context from SQLite memory
        historical_context = self.build_historical_context()

        # Step 2: Build the Phi prompt combining all insights
        prompt = farmer_advisor_prompt(
            user_query=user_query,
            sensor_summary=aggregated_context.get("sensor_summary", ""),
            soil_analysis=aggregated_context.get("soil_analysis", ""),
            weather_analysis=aggregated_context.get("weather_analysis", ""),
            historical_context=historical_context
        )

        # Step 3: Query Phi model for final response
        phi_response = query_phi(prompt, max_tokens=600)

        # Step 4: Parse Phi response for confidence and summary
        confidence = self.extract_confidence(phi_response)
        reasoning_summary = self.extract_reasoning_summary(phi_response)

        return {
            "agent_name": self.agent_name,
            "final_answer": phi_response,
            "reasoning_summary": reasoning_summary,
            "confidence_level": confidence
        }
