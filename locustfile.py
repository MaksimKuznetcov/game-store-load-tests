import os

SCENARIO = os.getenv("SCENARIO", "buyer").strip().lower()
LOAD_PROFILE = os.getenv("LOAD_PROFILE", "").strip().lower()

if SCENARIO == "race":
    from scenarios.race_condition import RaceConditionUser  # noqa: F401
else:
    from scenarios.buyer import BuyerUser  # noqa: F401

if LOAD_PROFILE:
    from shapes import GameStoreLoadShape  # noqa: F401
