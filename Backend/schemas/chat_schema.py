"""
schemas/chat_schema.py
Pydantic models for validating API request and response data.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class ChatRequest(BaseModel):
    """Input schema for /chat endpoint."""
    user_query: str


class ChatResponse(BaseModel):
    """Output schema for /chat endpoint."""
    user_query: str
    final_answer: str
    agents_used: List[str]
    reasoning_summary: str
    confidence_level: str  # "high", "medium", "low"


class HistoryRecord(BaseModel):
    """A single historical chat record retrieved from SQLite."""
    id: int
    user_query: str
    final_answer: str
    reasoning_summary: str
    confidence_level: str
    timestamp: str
    sensor_snapshot: Optional[str] = None  # JSON string of sensor data
