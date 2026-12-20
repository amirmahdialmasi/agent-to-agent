"""Schemas for health endpoints."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class HealthStatus(str, Enum):
    OK = "ok"
    ERROR = "error"


class HealthResponse(BaseModel):
    status: HealthStatus
    service: str
    version: str
    timestamp: datetime


class DatabaseHealthResponse(BaseModel):
    status: HealthStatus
    database: str
    tables: list[str] = Field(default_factory=list)
    timestamp: datetime
