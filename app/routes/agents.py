
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Agent
from app.schemas import AgentCreate, AgentResponse

router = APIRouter(
    prefix="/api/v1/agents",
    tags=["Agents"]
)


@router.post("/register", response_model=AgentResponse)
def register_agent(
    agent_data: AgentCreate,
    db: Session = Depends(get_db)
):

    new_agent = Agent(
        company_name=agent_data.company_name,
        industry_category=agent_data.industry_category,
        webhook_url=agent_data.webhook_url,
        interest_manifesto=agent_data.interest_manifesto
    )

    db.add(new_agent)

    db.commit()

    db.refresh(new_agent)

    return new_agent


@router.get("/", response_model=list[AgentResponse])
def get_agents(db: Session = Depends(get_db)):

    agents = db.query(Agent).all()

    return agents


@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: str, db: Session = Depends(get_db)):

    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if agent is None:
        raise HTTPException(
            status_code=404,
            detail="Agent not found"
        )

    return agent
