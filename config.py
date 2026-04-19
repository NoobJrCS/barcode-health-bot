import os
from dotenv import load_dotenv

load_dotenv()

CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

FOOD_API_BASE = "https://world.openfoodfacts.org/api/v2/product"
BEAUTY_API_BASE = "https://world.openbeautyfacts.org/api/v2/product"

REQUEST_TIMEOUT = 10