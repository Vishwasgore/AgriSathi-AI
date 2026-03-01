# AgriSathi AI - Multi-Agent Agricultural Intelligence Chatbot

A comprehensive agricultural decision-support system powered by multiple specialized AI agents. AgriSathi AI helps farmers make data-driven decisions using real-time sensor data, weather analysis, soil health monitoring, and market intelligence.

## 🌟 Features

- **Multi-Agent AI System**: 5 specialized agents working together
  - RpiSensorAgent: Fetches live farm sensor data from Raspberry Pi
  - SoilHealthAgent: Analyzes NPK, pH, and soil moisture
  - WeatherAgent: Analyzes temperature and humidity
  - DataAggregatorAgent: Combines insights from all agents
  - FarmerAdvisorAgent: Generates final recommendations

- **Dual LLM Strategy**:
  - TinyLLaMA for fast domain-specific analysis
  - Phi for high-quality reasoning and final advice

- **Real-time Sensor Integration**: Live data from Raspberry Pi via ngrok
- **Conversational UI**: ChatGPT-like interface for farmers
- **Historical Memory**: SQLite database stores all interactions
- **Chat History**: Review past conversations and recommendations

## 🏗️ Architecture

```
┌─────────────────┐
│  React Frontend │
│  (TypeScript)   │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────┐
│ FastAPI Backend │
│    (Python)     │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌──────────┐
│ Ollama │ │ SQLite   │
│ Models │ │ Database │
└────────┘ └──────────┘
         │
         ▼
┌─────────────────┐
│  Raspberry Pi   │
│  (Sensors)      │
└─────────────────┘
```

## 📁 Project Structure

```
AgriSathi-AI/
├── Backend/                    # FastAPI backend
│   ├── agents/                # AI agent implementations
│   ├── api/                   # REST API endpoints
│   ├── memory/                # SQLite database layer
│   ├── models/                # LLM client wrappers
│   ├── schemas/               # Pydantic models
│   ├── utils/                 # Prompt templates
│   └── main.py               # Application entry point
│
└── Frontend/                  # React frontend
    └── agrisathi-chat-main/
        ├── src/
        │   ├── components/   # React components
        │   ├── pages/        # Page components
        │   ├── lib/          # API service & utilities
        │   └── hooks/        # Custom React hooks
        └── package.json
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- Ollama (for running LLM models)
- Raspberry Pi with sensors (optional, for live data)

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd Backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install and configure Ollama**
   ```bash
   # Install Ollama from https://ollama.com
   ollama serve
   
   # Pull required models
   ollama pull tinyllama
   ollama pull phi
   ```

4. **Start the backend server**
   ```bash
   uvicorn main:app --reload --port 8000
   ```

   The backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd Frontend/agrisathi-chat-main
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Create environment file**
   ```bash
   # Create .env file
   echo "VITE_API_BASE_URL=http://localhost:8000" > .env
   ```

4. **Start the development server**
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:5173`

## 🔌 API Endpoints

### POST /api/chat
Send a farming query and receive AI-powered advice.

**Request:**
```json
{
  "user_query": "Do I need to irrigate my field today?"
}
```

**Response:**
```json
{
  "user_query": "Do I need to irrigate my field today?",
  "final_answer": "Based on current readings, your soil moisture is at 24%...",
  "agents_used": ["RpiSensorAgent", "SoilHealthAgent", "WeatherAgent", "DataAggregatorAgent", "FarmerAdvisorAgent"],
  "reasoning_summary": "Soil moisture is below optimal range...",
  "confidence_level": "high"
}
```

### GET /api/history?limit=10
Retrieve past chat interactions.

**Response:**
```json
[
  {
    "id": 1,
    "user_query": "Which crop should I grow?",
    "final_answer": "Based on your soil conditions...",
    "reasoning_summary": "Soil pH is optimal for wheat...",
    "confidence_level": "high",
    "timestamp": "2026-03-02T10:30:00",
    "sensor_snapshot": "{...}"
  }
]
```

## 🌾 Sensor Data

The system fetches live sensor data from a Raspberry Pi including:
- Temperature (°C)
- Humidity (%)
- Soil Moisture (%)
- Soil pH
- NPK values (Nitrogen, Phosphorus, Potassium in mg/kg)

## 🧪 Testing

**Backend:**
```bash
cd Backend
pytest
```

**Frontend:**
```bash
cd Frontend/agrisathi-chat-main
npm run test
```

## 🛠️ Technology Stack

**Backend:**
- FastAPI - Modern Python web framework
- Ollama - Local LLM inference
- SQLite - Lightweight database
- Pydantic - Data validation
- Requests - HTTP client

**Frontend:**
- React 18 - UI framework
- TypeScript - Type safety
- TanStack Query - Data fetching
- Tailwind CSS - Styling
- Vite - Build tool
- Shadcn/ui - UI components

## 📊 Database Schema

**sensor_readings table:**
- Stores raw sensor data snapshots
- Fields: temperature, humidity, soil_moisture, pH, NPK values

**chat_history table:**
- Stores user queries and AI responses
- Fields: user_query, final_answer, reasoning_summary, confidence_level, sensor_snapshot, agent_outputs

## 🤝 Contributing

This is a final-year engineering project. Contributions, suggestions, and feedback are welcome!

## 📝 License

This project is developed as part of an academic final-year project.

## 👥 Team

Final Year Engineering Project - AgriSathi AI

## 🙏 Acknowledgments

- Ollama for local LLM inference
- FastAPI for the excellent Python framework
- React and the open-source community

---

**Note:** Make sure Ollama is running and models are downloaded before starting the backend. The Raspberry Pi sensor integration requires proper ngrok configuration.
