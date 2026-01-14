from datetime import datetime, timedelta
from typing import List
from app.models import ActivityLog, ProductivityInsight
from app.repositories import ActivityRepositoryInterface

class LifeDesignService:
    def __init__(self, repo: ActivityRepositoryInterface):
        self.repo = repo

    def calculate_consistency(self, activities: List[ActivityLog]) -> float:
        """
        Logic: Calculates consistency (0.0 - 1.0) based on unique days active 
        in the last 7 days.
        """
        if not activities:
            return 0.0
        
        # Get unique dates from activities
        unique_days = {act.timestamp.date() for act in activities}
        return min(len(unique_days) / 7.0, 1.0)

    def generate_insights(self) -> ProductivityInsight:
        all_activities = self.repo.get_all_activities()
        
        # 1. Consistency Score
        consistency = self.calculate_consistency(all_activities)

        # 2. Threshold Alert (Wellness Warning)
        # Check "Health" minutes in the last 7 days
        one_week_ago = datetime.now() - timedelta(days=7)
        health_minutes = sum(
            act.value for act in all_activities 
            if act.activity_type == "Health" and act.timestamp >= one_week_ago
        )
        wellness_warning = health_minutes < 150  # Threshold from PDF

        # 3. Recommendation Engine
        learning_minutes = sum(act.value for act in all_activities if act.activity_type == "Learning")
        
        recommendation = "Keep up the good work!"
        # Logic: High Learning but Low Health -> "Rebalance"
        if learning_minutes > 300 and health_minutes < 150:
            recommendation = "You are focusing heavily on Learning. Consider rebalancing your growth plan with more Physical Wellness."

        return ProductivityInsight(
            consistency_score=round(consistency, 2),
            wellness_warning=wellness_warning,
            recommendation=recommendation
        )
        