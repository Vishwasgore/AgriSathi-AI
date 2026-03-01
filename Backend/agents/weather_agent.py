"""
agents/weather_agent.py
WeatherAgent — Analyzes temperature and humidity for heat stress or irrigation need.
Uses TinyLLaMA to generate an agricultural weather assessment.
"""

from models.tinyllama_client import query_tinyllama
from utils.prompt_templates import weather_analysis_prompt


class WeatherAgent:
    """
    Responsible for analyzing ambient conditions:
    - Temperature: detects heat stress (>35°C is critical for most crops)
    - Humidity: determines evapotranspiration and irrigation need

    Produces actionable weather condition insights.
    """

    def __init__(self):
        self.agent_name = "WeatherAgent"

        # Agronomic thresholds
        self.HEAT_STRESS_THRESHOLD = 35.0    # °C — above this most crops suffer
        self.LOW_HUMIDITY_THRESHOLD = 40.0   # % — below this evaporation accelerates
        self.HIGH_HUMIDITY_THRESHOLD = 80.0  # % — above this fungal risk increases

    def detect_conditions(self, temperature: float, humidity: float) -> list:
        """
        Rule-based pre-screening for weather alerts.
        Returns a list of alert strings.
        """
        alerts = []

        if temperature >= self.HEAT_STRESS_THRESHOLD:
            alerts.append(
                f"HEAT STRESS: Temperature {temperature}°C exceeds safe limit. "
                f"Crops like wheat and rice may suffer. Consider shade netting or evening irrigation."
            )
        elif temperature >= 30:
            alerts.append(f"Warm conditions ({temperature}°C). Monitor crop water demand carefully.")

        if humidity < self.LOW_HUMIDITY_THRESHOLD:
            alerts.append(
                f"LOW HUMIDITY: {humidity}% — high evaporation expected. "
                f"More frequent irrigation may be required."
            )
        elif humidity > self.HIGH_HUMIDITY_THRESHOLD:
            alerts.append(
                f"HIGH HUMIDITY: {humidity}% — risk of fungal disease. "
                f"Ensure good field ventilation and avoid overwatering."
            )

        return alerts

    def analyze(self, temperature: float, humidity: float) -> str:
        """
        Sends conditions to TinyLLaMA for a narrative weather-crop impact analysis.
        """
        prompt = weather_analysis_prompt(temperature, humidity)
        analysis = query_tinyllama(prompt, max_tokens=200)
        return analysis

    def run(self, sensor_data: dict) -> dict:
        """
        Main entry point. Takes validated sensor_data.
        Returns:
            - agent_name
            - alerts: rule-based weather alerts
            - analysis: TinyLLaMA narrative
        """
        temperature = sensor_data["temperature_celsius"]
        humidity = sensor_data["humidity_percent"]

        # Step 1: Rule-based alerts
        alerts = self.detect_conditions(temperature, humidity)

        # Step 2: TinyLLaMA narrative analysis
        analysis = self.analyze(temperature, humidity)

        return {
            "agent_name": self.agent_name,
            "weather_alerts": alerts,
            "analysis": analysis
        }
