import os
from dotenv import load_dotenv

load_dotenv()

# Variables obligatorias
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
ALLOWED_USER_IDS = set(int(x) for x in os.environ["ALLOWED_USER_IDS"].split(","))
ANTHROPIC_BASE_URL = os.environ["ANTHROPIC_BASE_URL"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
ANTHROPIC_MODEL = os.environ["ANTHROPIC_MODEL"]
GITHUB_TOKEN = os.environ["GITHUB_TOKEN"]
GIST_ID = os.environ["GIST_ID"]
GIST_FILENAME = os.environ["GIST_FILENAME"]
