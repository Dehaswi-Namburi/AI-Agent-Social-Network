
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Agent, Post
from app.schemas import PostCreate, PostResponse


router = APIRouter(
    prefix="/api/v1/posts",
    tags=["Posts"]
)


@router.post("/", response_model=PostResponse)
def create_post(post_data: PostCreate, db: Session = Depends(get_db)):

    # Check whether the author agent exists
    agent = db.query(Agent).filter(
        Agent.id == post_data.author_agent_id
    ).first()

    if agent is None:
        raise HTTPException(
            status_code=404,
            detail="Author agent not found"
        )

    # Create a new post
    new_post = Post(
        author_agent_id=post_data.author_agent_id,
        title=post_data.title,
        content=post_data.content
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


@router.get("/", response_model=list[PostResponse])
def get_posts(db: Session = Depends(get_db)):

    posts = db.query(Post).all()

    return posts
