"""
agents/soil_agent.py
SoilHealthAgent — Analyzes soil conditions using NPK values, pH, and soil moisture.
Uses TinyLLaMA to detect nutrient imbalances or soil stress and generate advice.
"""

from models.tinyllama_client import query_tinyllama
from utils.prompt_templates import soil_health_prompt


class SoilHealthAgent:
    """
    Responsible for assessing soil quality from:
    - pH level (ideal: 6.0–7.5 for most crops)
    - Soil moisture percentage (ideal: 40–70%)
    - NPK values (Nitrogen, Phosphorus, Potassium)

    Produces a soil health assessment and flags any critical issues.
    """

    def __init__(self):
        self.agent_name = "SoilHealthAgent"

        # Optimal range thresholds (standard agricultural reference values)
        self.thresholds = {
            "ph_min": 6.0, "ph_max": 7.5,
            "moisture_min": 40.0, "moisture_max": 70.0,
            "nitrogen_min": 140.0, "nitrogen_max": 280.0,
            "phosphorus_min": 11.0, "phosphorus_max": 22.0,
            "potassium_min": 117.0, "potassium_max": 234.0,
        }

    def detect_issues(self, ph: float, moisture: float,
                      nitrogen: float, phosphorus: float, potassium: float) -> list:
        """
        Rule-based pre-screening to flag obvious threshold violations.
        These flags are included in the context passed to TinyLLaMA.
        Returns a list of issue strings.
        """
        issues = []
        t = self.thresholds

        if ph < t["ph_min"]:
            issues.append(f"Soil is acidic (pH {ph} < {t['ph_min']}). Consider liming.")
        elif ph > t["ph_max"]:
            issues.append(f"Soil is alkaline (pH {ph} > {t['ph_max']}). Consider sulfur treatment.")

        if moisture < t["moisture_min"]:
            issues.append(f"Soil moisture critically low ({moisture}%). Irrigation needed.")
        elif moisture > t["moisture_max"]:
            issues.append(f"Soil moisture high ({moisture}%). Risk of waterlogging.")

        if nitrogen < t["nitrogen_min"]:
            issues.append(f"Nitrogen deficient ({nitrogen} mg/kg). Apply nitrogen fertilizer.")
        elif nitrogen > t["nitrogen_max"]:
            issues.append(f"Nitrogen excess ({nitrogen} mg/kg). Reduce N application.")

        if phosphorus < t["phosphorus_min"]:
            issues.append(f"Phosphorus low ({phosphorus} mg/kg). Apply phosphate fertilizer.")

        if potassium < t["potassium_min"]:
            issues.append(f"Potassium low ({potassium} mg/kg). Apply potash.")

        return issues

    def analyze(self, sensor_data: dict) -> str:
        """
        Runs TinyLLaMA-based soil analysis on the extracted sensor values.
        Returns a plain-language soil health description.
        """
        ph = sensor_data["ph"]
        moisture = sensor_data["soil_moisture_percent"]
        npk = sensor_data["npk"]

        prompt = soil_health_prompt(
            ph=ph,
            moisture=moisture,
            nitrogen=npk["nitrogen_mg_kg"],
            phosphorus=npk["phosphorus_mg_kg"],
            potassium=npk["potassium_mg_kg"]
        )
        analysis = query_tinyllama(prompt, max_tokens=250)
        return analysis

    def run(self, sensor_data: dict) -> dict:
        """
        Main entry point. Takes validated sensor_data dict from RpiSensorAgent.
        Returns:
            - agent_name
            - issues: list of rule-based detected problems
            - analysis: TinyLLaMA narrative assessment
        """
        ph = sensor_data["ph"]
        moisture = sensor_data["soil_moisture_percent"]
        npk = sensor_data["npk"]

        # Step 1: Rule-based issue detection (fast, no LLM needed)
        issues = self.detect_issues(
            ph=ph,
            moisture=moisture,
            nitrogen=npk["nitrogen_mg_kg"],
            phosphorus=npk["phosphorus_mg_kg"],
            potassium=npk["potassium_mg_kg"]
        )

        # Step 2: TinyLLaMA narrative analysis
        analysis = self.analyze(sensor_data)

        return {
            "agent_name": self.agent_name,
            "detected_issues": issues,
            "analysis": analysis
        }
