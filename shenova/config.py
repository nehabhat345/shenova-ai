"""
Configuration for Shenova AI.
"""

from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:

    APP_NAME: str = "Shenova AI"
    VERSION: str = "1.0.0"

    HF_TOKEN: str = os.getenv("HF_TOKEN", "")

    # Better reasoning model
    MODEL_ID: str = "Qwen/Qwen2.5-3B-Instruct"

    # Agent reasoning budget
    MAX_STEPS: int = 8

    GAIA_MODE: bool = True


settings = Settings()