import os


DEFAULT_MODEL = os.getenv("SAHAYA_MODEL", "gpt-4o-mini")
DEFAULT_TEMPERATURE = float(os.getenv("SAHAYA_TEMPERATURE", "0.7"))
