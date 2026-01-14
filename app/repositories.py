from abc import ABC, abstractmethod
from typing import List
from app.models import ActivityLog

# 1. The Interface (Abstract Base Class)
class ActivityRepositoryInterface(ABC):
    @abstractmethod
    def add_activity(self, activity: ActivityLog):
        pass

    @abstractmethod
    def get_activities_by_goal(self, goal_id: str) -> List[ActivityLog]:
        pass

    @abstractmethod
    def get_all_activities(self) -> List[ActivityLog]:
        pass

# 2. The Implementation (In-Memory Dictionary)
class InMemoryActivityRepository(ActivityRepositoryInterface):
    def __init__(self):
        # Acts as our "Database"
        self._storage: List[ActivityLog] = []

    def add_activity(self, activity: ActivityLog):
        self._storage.append(activity)

    def get_activities_by_goal(self, goal_id: str) -> List[ActivityLog]:
        return [log for log in self._storage if log.goal_id == goal_id]

    def get_all_activities(self) -> List[ActivityLog]:
        return self._storage