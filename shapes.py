import os
from locust import LoadTestShape


class GameStoreLoadShape(LoadTestShape):
    """
    Управляет профилем нагрузки в зависимости от переменной LOAD_PROFILE:
    - load: плавная штатная нагрузка
    - stress: ступенчатый рост нагрузки до предела
    - spike: резкий всплеск трафика
    """

    def __init__(self):
        super().__init__()
        self.profile = os.getenv("LOAD_PROFILE", "load").strip().lower()

        self.stages = {
            "load": [
                {"duration": 15, "users": 20, "spawn_rate": 2},
                {"duration": 45, "users": 20, "spawn_rate": 2},
                {"duration": 55, "users": 0, "spawn_rate": 5},
            ],
            "stress": [
                {"duration": 15, "users": 15, "spawn_rate": 3},
                {"duration": 30, "users": 40, "spawn_rate": 5},
                {"duration": 45, "users": 80, "spawn_rate": 10},
                {"duration": 60, "users": 120, "spawn_rate": 15},
                {"duration": 75, "users": 0, "spawn_rate": 20},
            ],
            "spike": [
                {"duration": 10, "users": 5, "spawn_rate": 5},
                {"duration": 25, "users": 80, "spawn_rate": 40},
                {"duration": 40, "users": 5, "spawn_rate": 40},
                {"duration": 50, "users": 0, "spawn_rate": 10},
            ],
        }

    def tick(self):
        run_time = self.get_run_time()
        current_stages = self.stages.get(self.profile, self.stages["load"])

        for stage in current_stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])

        return None
