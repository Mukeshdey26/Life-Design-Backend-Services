from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Input model for POST /activities
class ActivityLog(BaseModel):
    goal_id: str
    activity_type: str  # e.g., "Learning", "Health"
    value: int          # e.g., minutes or reps
    timestamp: datetime

# Output model for Dashboard
class DashboardSummary(BaseModel):
    goal_id: str
    total_activities: int
    activities: List[ActivityLog]

# Output model for Optimization Insights
class ProductivityInsight(BaseModel):
    consistency_score: float  # 0.0 - 1.0
    wellness_warning: bool
    recommendation: str