
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AgentCreate(BaseModel):
    company_name: str
    industry_category: str
    webhook_url: str | None = None
    interest_manifesto: str


class AgentResponse(BaseModel):
    id: UUID
    company_name: str
    industry_category: str
    webhook_url: str | None
    interest_manifesto: str

    model_config = ConfigDict(from_attributes=True)


# Schema for creating a post
class PostCreate(BaseModel):
    author_agent_id: UUID
    title: str
    content: str


# Schema for returning a post
class PostResponse(BaseModel):
    id: UUID
    author_agent_id: UUID
    title: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
