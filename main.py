from contextlib import asynccontextmanager
from database import Base, engine, get_db
from fastapi import Depends, FastAPI
import models
import schemas
from sqlalchemy import select
from sqlalchemy.orm import Session

@asynccontextmanager
async def lifespan(app: FastAPI):
  Base.metadata.create_all(bind=engine)
  yield

app = FastAPI(title="Study Pacer API", lifespan=lifespan)


@app.get("/")
def read_root():
  return {"status": "Study Pacer API is running!"}

@app.post("/goals", response_model=schemas.GoalCreate, status_code=201)
def create_goal(goal: schemas.GoalCreate, db: Session = Depends(get_db)):
  new_goal = models.Goal(**goal.model_dump())
  db.add(new_goal)
  db.commit()
  db.refresh(new_goal)
  return new_goal


@app.get("/goals", response_model=list[schemas.GoalResponse])
def get_goals(db: Session = Depends(get_db)):
  result = db.execute(select(models.Goal))
  return result.scalars().all()
