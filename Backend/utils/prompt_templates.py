"""
utils/prompt_templates.py
Centralized prompt templates for all agents.
Keeping prompts here makes them easy to tune and evaluate.
"""


def sensor_summary_prompt(sensor_data: dict) -> str:
    """
    TinyLLaMA prompt: Summarize raw sensor values in plain agricultural language.
    """
    return f"""You are an agricultural sensor analyst. 
Summarize the following farm sensor readings in 2-3 plain sentences for a farmer advisor.
Focus only on what the values indicate about current farm conditions.

Sensor Readings:
- Temperature: {sensor_data.get('temperature_celsius')}°C
- Humidity: {sensor_data.get('humidity_percent')}%
- Soil Moisture: {sensor_data.get('soil_moisture_percent')}%
- Soil pH: {sensor_data.get('ph')}
- Nitrogen (N): {sensor_data.get('npk', {}).get('nitrogen_mg_kg')} mg/kg
- Phosphorus (P): {sensor_data.get('npk', {}).get('phosphorus_mg_kg')} mg/kg
- Potassium (K): {sensor_data.get('npk', {}).get('potassium_mg_kg')} mg/kg

Provide a brief, factual summary:"""


def soil_health_prompt(ph: float, moisture: float, nitrogen: float,
                       phosphorus: float, potassium: float) -> str:
    """
    TinyLLaMA prompt: Analyze soil health from NPK, pH, and moisture values.
    """
    return f"""You are a soil science expert advising farmers.
Analyze the following soil values and identify any nutrient imbalances or stress conditions.

Soil Data:
- pH: {ph} (optimal range: 6.0–7.5)
- Soil Moisture: {moisture}% (optimal: 40–70%)
- Nitrogen (N): {nitrogen} mg/kg (optimal: 140–280 mg/kg)
- Phosphorus (P): {phosphorus} mg/kg (optimal: 11–22 mg/kg)
- Potassium (K): {potassium} mg/kg (optimal: 117–234 mg/kg)

In 2-3 sentences, describe the soil health status and any deficiencies or excesses:"""


def weather_analysis_prompt(temperature: float, humidity: float) -> str:
    """
    TinyLLaMA prompt: Analyze weather conditions for heat stress or irrigation need.
    """
    return f"""You are an agricultural meteorologist.
Assess the current weather conditions for a farm and their impact on crops.

Current Conditions:
- Temperature: {temperature}°C
- Humidity: {humidity}%

Identify:
1. Any heat stress risk to crops (high risk if temp > 35°C)
2. Whether irrigation may be needed based on humidity

Respond in 2-3 sentences:"""


def farmer_advisor_prompt(
    user_query: str,
    sensor_summary: str,
    soil_analysis: str,
    weather_analysis: str,
    historical_context: str
) -> str:
    """
    Phi model prompt: Final integrated recommendation for the farmer.
    This is the most important prompt — Phi uses all agent insights + history.
    """
    return f"""You are AgriSathi, an expert agricultural advisor helping Indian farmers.
You have received analysis from multiple specialized agents. Use all insights to answer
the farmer's question with clear, actionable advice.

=== FARMER'S QUESTION ===
{user_query}

=== SENSOR SUMMARY (from field sensors) ===
{sensor_summary}

=== SOIL HEALTH ANALYSIS ===
{soil_analysis}

=== WEATHER & CLIMATE ANALYSIS ===
{weather_analysis}

=== HISTORICAL CONTEXT (past interactions) ===
{historical_context}

=== YOUR TASK ===
1. Directly answer the farmer's question.
2. Provide 2-3 specific, actionable recommendations.
3. Explain your reasoning briefly.
4. End with a confidence level: [HIGH / MEDIUM / LOW] and why.

Keep language simple, practical, and farmer-friendly. Respond in English."""
