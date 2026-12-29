import random
from locust import HttpUser, between, task


class CatalogUser(HttpUser):
    wait_time = between(1, 2)

    @task(3)
    def get_games(self):
        self.client.get("/api/games")

    @task(1)
    def filter_games(self):
        genre = random.choice(["RPG", "Action", "Indie"])
        self.client.get(f"/api/games?genre={genre}", name="/api/games?genre=[genre]")
