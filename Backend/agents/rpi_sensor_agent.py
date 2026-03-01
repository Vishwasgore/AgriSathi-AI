"""
agents/rpi_sensor_agent.py
RpiSensorAgent — Fetches live sensor data from the Raspberry Pi via ngrok URL.
Validates the data and generates a plain-language summary using TinyLLaMA.
"""

import requests
from models.tinyllama_client import query_tinyllama
from utils.prompt_templates import sensor_summary_prompt

# The ngrok URL where the Raspberry Pi streams live sensor data
RPI_DATA_URL = "https://mamie-prognosticable-chadwick.ngrok-free.dev"


class RpiSensorAgent:
    """
    Agent responsible for:
    1. Fetching the latest sensor reading from the deployed Raspberry Pi
    2. Validating that required agricultural fields are present and numeric
    3. Generating a plain-language sensor summary via TinyLLaMA
    """

    def __init__(self):
        self.agent_name = "RpiSensorAgent"

    def fetch_sensor_data(self) -> dict:
        """
        Makes an HTTP GET request to the Raspberry Pi ngrok endpoint.
        Returns the parsed JSON response as a dict.
        Raises ConnectionError if the Pi is unreachable.
        """
        try:
            response = requests.get(RPI_DATA_URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data
        except requests.exceptions.ConnectionError:
            raise ConnectionError(f"Cannot reach Raspberry Pi at {RPI_DATA_URL}. Check ngrok tunnel.")
        except requests.exceptions.Timeout:
            raise TimeoutError("Raspberry Pi sensor endpoint timed out.")
        except Exception as e:
            raise RuntimeError(f"Failed to fetch sensor data: {str(e)}")

    def validate_sensor_data(self, data: dict) -> dict:
        """
        Validates that all required agricultural fields are present and numeric.
        Ignores irrelevant fields like status, market_warning, location.
        Returns a cleaned and validated sensor dict.
        """
        required_fields = [
            "temperature_celsius",
            "humidity_percent",
            "soil_moisture_percent",
            "ph"
        ]

        # Validate top-level numeric fields
        for field in required_fields:
            value = data.get(field)
            if value is None:
                raise ValueError(f"Missing sensor field: {field}")
            if not isinstance(value, (int, float)):
                raise ValueError(f"Sensor field '{field}' is not numeric: {value}")

        # Validate NPK sub-fields
        npk = data.get("npk", {})
        for npk_key in ["nitrogen_mg_kg", "phosphorus_mg_kg", "potassium_mg_kg"]:
            if not isinstance(npk.get(npk_key), (int, float)):
                raise ValueError(f"NPK field '{npk_key}' is missing or non-numeric.")

        # Return only the fields we care about (ignore status, market_warning, location)
        return {
            "node_id": data.get("node_id", "unknown"),
            "timestamp": data.get("timestamp"),
            "temperature_celsius": float(data["temperature_celsius"]),
            "humidity_percent": float(data["humidity_percent"]),
            "soil_moisture_percent": float(data["soil_moisture_percent"]),
            "ph": float(data["ph"]),
            "npk": {
                "nitrogen_mg_kg": float(npk["nitrogen_mg_kg"]),
                "phosphorus_mg_kg": float(npk["phosphorus_mg_kg"]),
                "potassium_mg_kg": float(npk["potassium_mg_kg"])
            }
        }

    def summarize(self, sensor_data: dict) -> str:
        """
        Uses TinyLLaMA to generate a short plain-language summary of sensor conditions.
        """
        prompt = sensor_summary_prompt(sensor_data)
        summary = query_tinyllama(prompt, max_tokens=200)
        return summary

    def run(self) -> dict:
        """
        Main entry point for this agent.
        Returns a dict with:
            - sensor_data: validated sensor dict
            - summary: TinyLLaMA plain-language summary
            - agent_name: identifier for tracking
        """
        raw_data = self.fetch_sensor_data()
        validated_data = self.validate_sensor_data(raw_data)
        summary = self.summarize(validated_data)

        return {
            "agent_name": self.agent_name,
            "sensor_data": validated_data,
            "summary": summary
        }
