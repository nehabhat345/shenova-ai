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

    MODEL_ID: str = os.getenv(
        "MODEL_ID",
        "Qwen/Qwen2.5-1.5B-Instruct"
    )

    MAX_STEPS: int = int(
        os.getenv(
            "MAX_STEPS",
            "3"
        )
    )

    GAIA_MODE: bool = True


settings = Settings()