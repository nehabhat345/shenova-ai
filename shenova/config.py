from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    APP_NAME: str = "Shenova AI"
    VERSION: str = "1.0.0"
    HF_TOKEN: str = os.getenv("HF_TOKEN", "")
    MODEL_ID: str = "Qwen/Qwen2.5-1.5B-Instruct"

    # Keep the first GAIA tests fast.
    MAX_STEPS: int = 1
    MAX_NEW_TOKENS: int = 32

    GAIA_MODE: bool = True


settings = Settings()
