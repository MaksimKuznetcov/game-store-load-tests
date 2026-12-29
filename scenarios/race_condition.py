import os
import uuid
from locust import HttpUser, between, task

TARGET_GAME_ID = int(os.getenv("TARGET_GAME_ID", "6"))


class RaceConditionUser(HttpUser):
    wait_time = between(0.05, 0.1)

    def on_start(self):
        username = f"race_{uuid.uuid4().hex[:10]}"
        password = "pass1234"

        reg_res = self.client.post(
            "/api/auth/register",
            json={"username": username, "password": password},
        )
        if reg_res.status_code != 201:
            return

        login_res = self.client.post(
            "/api/auth/login",
            data={"username": username, "password": password},
        )
        if login_res.status_code == 200:
            token = login_res.json()["access_token"]
            self.client.headers.update({"Authorization": f"Bearer {token}"})
            self.client.post("/api/wallet/topup", json={"amount": 5000})

    @task(5)
    def buy_limited_game(self):
        with self.client.post(
            "/api/orders/buy",
            json={"game_id": TARGET_GAME_ID},
            name="/api/orders/buy [race]",
            catch_response=True,
        ) as response:
            if response.status_code == 201:
                response.success()
            elif response.status_code == 400 and "закончились" in response.text:
                response.success()
            else:
                response.failure(f"Unexpected status {response.status_code}: {response.text}")

    @task(1)
    def verify_stock_integrity(self):
        with self.client.get(
            "/api/games",
            name="/api/games [check stock]",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                games = response.json()
                target = next((g for g in games if g["id"] == TARGET_GAME_ID), None)
                if target and target["stock"] < 0:
                    response.failure(f"Race condition detected! Stock went negative: {target['stock']}")
                else:
                    response.success()
