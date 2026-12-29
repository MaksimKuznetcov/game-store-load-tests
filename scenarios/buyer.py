import random
import uuid
from locust import HttpUser, between, task


class BuyerUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.username = f"load_{uuid.uuid4().hex[:10]}"
        self.password = "pass1234"
        self.games = []

        reg_res = self.client.post(
            "/api/auth/register",
            json={"username": self.username, "password": self.password},
        )
        if reg_res.status_code != 201:
            return

        login_res = self.client.post(
            "/api/auth/login",
            data={"username": self.username, "password": self.password},
        )
        if login_res.status_code == 200:
            token = login_res.json()["access_token"]
            self.client.headers.update({"Authorization": f"Bearer {token}"})

            # Сразу пополняем баланс на 10 000 ₽, чтобы хватило на несколько покупок
            self.client.post("/api/wallet/topup", json={"amount": 10000})

        games_res = self.client.get("/api/games")
        if games_res.status_code == 200:
            self.games = games_res.json()

    @task(5)
    def browse_catalog(self):
        self.client.get("/api/games")

    @task(3)
    def filter_catalog(self):
        genre = random.choice(["RPG", "Action", "Indie"])
        self.client.get(f"/api/games?genre={genre}", name="/api/games?genre=[genre]")

    @task(2)
    def buy_game(self):
        if not self.games:
            return

        game = random.choice(self.games)
        promo = "SALE20" if game["price"] >= 1000 and random.random() < 0.3 else None

        with self.client.post(
            "/api/orders/buy",
            json={"game_id": game["id"], "promo_code": promo},
            name="/api/orders/buy",
            catch_response=True,
        ) as response:
            # 400 (недостаточно средств или закончились ключи) — штатный бизнес-ответ под нагрузкой
            if response.status_code in (201, 400):
                response.success()
            else:
                response.failure(f"Unexpected status {response.status_code}: {response.text}")

    @task(1)
    def check_my_orders(self):
        self.client.get("/api/orders/my")
