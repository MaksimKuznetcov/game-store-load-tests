import os

SCENARIO = os.getenv("SCENARIO", "buyer").strip().lower()


if SCENARIO == "race":
    from scenarios.race_condition import RaceConditionUser  # noqa: F401
else:
    from scenarios.buyer import BuyerUser  # noqa: F401
