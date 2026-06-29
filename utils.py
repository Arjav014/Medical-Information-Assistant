import os
import logging
import sys
from pathlib import Path

# Base workspace directory
BASE_DIR = Path(__file__).resolve().parent

def load_env():
    """Reads .env file manually and populates os.environ."""
    env_path = BASE_DIR / ".env"
    if env_path.exists():
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if "=" in line:
                    key, val = line.split("=", 1)
                    # Strip quotes if present
                    key = key.strip()
                    val = val.strip().strip("'").strip('"')
                    os.environ[key] = val

def get_logger(name):
    """Sets up and returns a unified logger configuration."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter("%(asctime)s - [%(levelname)s] - %(name)s - %(message)s")
        
        # Stream handler for standard output
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)
    return logger
