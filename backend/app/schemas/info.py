"""Schema for the application information endpoint."""

from pydantic import BaseModel, Field


class InfoResponse(BaseModel):
    service: str
    version: str
    environment: str
    api_prefix: str
    milestone: str
    capabilities: list[str] = Field(default_factory=list)
