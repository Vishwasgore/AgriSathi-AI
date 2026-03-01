"""
agents/aggregator_agent.py
DataAggregatorAgent — Combines outputs from RpiSensorAgent, SoilHealthAgent,
and WeatherAgent into a structured context package for FarmerAdvisorAgent.

No LLM is used here. This is pure Python logic.
"""


class DataAggregatorAgent:
    """
    Merges outputs from all domain agents into a single, structured dict.
    This becomes the input context for the final FarmerAdvisorAgent (Phi model).

    The aggregator:
    - Counts total issues across agents
    - Determines an overall urgency level (high/medium/low)
    - Structures text summaries for each domain
    """

    def __init__(self):
        self.agent_name = "DataAggregatorAgent"

    def determine_urgency(self, soil_issues: list, weather_alerts: list) -> str:
        """
        Simple rule: count detected issues/alerts to estimate urgency.
        This feeds into the Phi prompt to help it calibrate confidence.
        """
        total_issues = len(soil_issues) + len(weather_alerts)

        if total_issues >= 3:
            return "HIGH"
        elif total_issues >= 1:
            return "MEDIUM"
        else:
            return "LOW"

    def run(
        self,
        sensor_result: dict,
        soil_result: dict,
        weather_result: dict
    ) -> dict:
        """
        Combines agent outputs into a unified context dict.

        Args:
            sensor_result: Output from RpiSensorAgent.run()
            soil_result: Output from SoilHealthAgent.run()
            weather_result: Output from WeatherAgent.run()

        Returns:
            aggregated dict with structured insights for FarmerAdvisorAgent
        """

        soil_issues = soil_result.get("detected_issues", [])
        weather_alerts = weather_result.get("weather_alerts", [])
        urgency = self.determine_urgency(soil_issues, weather_alerts)

        aggregated = {
            "agent_name": self.agent_name,

            # Raw sensor data (passed through for memory storage)
            "sensor_data": sensor_result.get("sensor_data", {}),

            # Textual summaries from each domain agent
            "sensor_summary": sensor_result.get("summary", "No sensor summary available."),
            "soil_analysis": soil_result.get("analysis", "No soil analysis available."),
            "weather_analysis": weather_result.get("analysis", "No weather analysis available."),

            # Structured issue lists
            "soil_issues": soil_issues,
            "weather_alerts": weather_alerts,

            # Overall urgency derived from issue count
            "urgency_level": urgency,

            # List of agents that ran (for API response)
            "agents_used": [
                sensor_result.get("agent_name", "RpiSensorAgent"),
                soil_result.get("agent_name", "SoilHealthAgent"),
                weather_result.get("agent_name", "WeatherAgent"),
                self.agent_name
            ]
        }

        return aggregated
