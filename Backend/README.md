# AgriSathi AI — Multi-Agent Agricultural Intelligence Backend

A FastAPI backend with a 5-agent AI pipeline for smart farm decision support.

---

## Project Structure

```
backend/
├── main.py                          # FastAPI app entry point
├── requirements.txt
├── api/
│   └── chat.py                      # POST /chat and GET /history endpoints
├── agents/
│   ├── rpi_sensor_agent.py          # Fetches Pi data + TinyLLaMA sensor summary
│   ├── soil_agent.py                # NPK/pH/moisture analysis via TinyLLaMA
│   ├── weather_agent.py             # Temp/humidity analysis via TinyLLaMA
│   ├── aggregator_agent.py          # Combines all agent outputs (no LLM)
│   └── farmer_advisor_agent.py      # Final recommendation via Phi model
├── models/
│   ├── tinyllama_client.py          # Ollama TinyLLaMA HTTP client
│   └── phi_client.py                # Ollama Phi HTTP client
├── memory/
│   └── database.py                  # SQLite: schema, save, retrieve functions
├── schemas/
│   └── chat_schema.py               # Pydantic request/response models
└── utils/
    └── prompt_templates.py          # All LLM prompts in one place
```

---

## Setup Instructions

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Install and start Ollama
```bash
# Install Ollama: https://ollama.com
ollama serve                          # Start Ollama server (port 11434)
ollama pull tinyllama                 # Download TinyLLaMA model
ollama pull phi                       # Download Phi model
```

### 3. Start the backend
```bash
uvicorn main:app --reload --port 8000
```

---

## SQLite Database Schema

**File:** `memory/agrisathi_memory.db` (auto-created on first run)

### Table: `sensor_readings`
| Column | Type | Description |
|---|---|---|
| id | INTEGER PK | Auto-increment |
| node_id | TEXT | Raspberry Pi node ID |
| temperature_celsius | REAL | Ambient temperature |
| humidity_percent | REAL | Relative humidity |
| soil_moisture_percent | REAL | Volumetric soil moisture |
| ph | REAL | Soil pH level |
| nitrogen | REAL | Nitrogen in mg/kg |
| phosphorus | REAL | Phosphorus in mg/kg |
| potassium | REAL | Potassium in mg/kg |
| timestamp | TEXT | ISO 8601 datetime |

### Table: `chat_history`
| Column | Type | Description |
|---|---|---|
| id | INTEGER PK | Auto-increment |
| user_query | TEXT | Farmer's question |
| final_answer | TEXT | Phi model's advice |
| reasoning_summary | TEXT | Short 2-sentence summary |
| confidence_level | TEXT | "high", "medium", or "low" |
| sensor_snapshot | TEXT | JSON of sensor data at query time |
| agent_outputs | TEXT | JSON of all intermediate agent outputs |
| timestamp | TEXT | ISO 8601 datetime |

---

## API Usage

### POST /api/chat

**Request:**
```json
POST http://localhost:8000/api/chat
Content-Type: application/json

{
  "user_query": "Do I need to irrigate my field today?"
}
```

**Response:**
```json
{
  "user_query": "Do I need to irrigate my field today?",
  "final_answer": "Based on current readings, your soil moisture is at 0% which is critically low, and the temperature is 33.5°C with only 43% humidity. Irrigation is strongly recommended today, preferably in the early morning or evening to reduce evaporation losses.\n\n**Recommendations:**\n1. Irrigate immediately — soil moisture is critically low.\n2. Apply water for 30–45 minutes, targeting the root zone.\n3. Monitor moisture levels again after 6 hours.\n\nReasoning: The combination of near-zero soil moisture and high temperature creates acute water stress risk for any standing crop. Historical data shows moisture has not recovered in recent readings.\n\n[HIGH] Confidence — sensor data clearly indicates urgent irrigation need.",
  "agents_used": [
    "RpiSensorAgent",
    "SoilHealthAgent",
    "WeatherAgent",
    "DataAggregatorAgent",
    "FarmerAdvisorAgent"
  ],
  "reasoning_summary": "Based on current readings, your soil moisture is at 0% which is critically low, and the temperature is 33.5°C with only 43% humidity.",
  "confidence_level": "high"
}
```

---

### GET /api/history

**Request:**
```
GET http://localhost:8000/api/history?limit=5
```

**Response:**
```json
[
  {
    "id": 1,
    "user_query": "Do I need to irrigate my field today?",
    "final_answer": "Irrigation is strongly recommended...",
    "reasoning_summary": "Soil moisture critically low at 0%...",
    "confidence_level": "high",
    "timestamp": "2026-03-01T23:50:12.345678",
    "sensor_snapshot": "{\"node_id\": \"agrosphere_edge_001\", ...}"
  }
]
```

---

## Agent Pipeline Flow

```
User Query
    │
    ▼
RpiSensorAgent ──► Fetch Pi data ──► Validate ──► TinyLLaMA Summary
    │
    ├──► SoilHealthAgent ──► Rule checks + TinyLLaMA soil analysis
    │
    ├──► WeatherAgent ──► Rule checks + TinyLLaMA weather analysis
    │
    ▼
DataAggregatorAgent ──► Merge all outputs + urgency level
    │
    ▼
FarmerAdvisorAgent (Phi) ──► Final advice + confidence level
    │
    ▼
SQLite Memory ──► Save interaction
    │
    ▼
API Response
```

---

## Notes for Evaluation / Viva

- **Multi-agent architecture**: Each agent has single responsibility (SRP)
- **Dual-model strategy**: TinyLLaMA for speed, Phi for reasoning quality
- **Memory system**: SQLite stores full history for continuous improvement
- **Rule-based + LLM hybrid**: Threshold checks catch obvious issues before LLM
- **Prompt engineering**: All prompts centralized in `utils/prompt_templates.py`
- **No frontend**: Pure REST API backend, testable with curl or Postman
