from fastapi import APIRouter, HTTPException, Depends
from app.models import ActivityLog, DashboardSummary, ProductivityInsight
from app.repositories import InMemoryActivityRepository
from app.services import LifeDesignService

router = APIRouter()

# Dependency Injection setup
# This ensures we use the same repository instance across requests
repo = InMemoryActivityRepository()
service = LifeDesignService(repo)

@router.post("/activities", response_model=dict)
def log_activity(activity: ActivityLog):
    repo.add_activity(activity)
    return {"message": "Activity logged successfully", "data": activity}

@router.get("/dashboard/{goal_id}", response_model=DashboardSummary)
def get_dashboard(goal_id: str):
    activities = repo.get_activities_by_goal(goal_id)
    return DashboardSummary(
        goal_id=goal_id,
        total_activities=len(activities),
        activities=activities
    )

@router.get("/insights/optimization", response_model=ProductivityInsight)
def get_insights():
    return service.generate_insights()