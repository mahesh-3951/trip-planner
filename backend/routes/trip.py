from fastapi import APIRouter
from agents.planner import plan_trip

router = APIRouter()

@router.post("/plan-trip")
def create_trip(data: dict):
    return {"result": plan_trip(data)}