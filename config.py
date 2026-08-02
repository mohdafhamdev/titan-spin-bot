import os

BOT_TOKEN = os.environ["8941315572:AAEAVu8gqYp5L5iIctPkwnLGOZH2-TplJBQ"]

# Comma-separated list of admin Telegram user IDs, e.g. "123456789,987654321"
ADMIN_IDS = [int(uid.strip()) for uid in os.environ.get("ADMIN_IDS", "977205620").split(",") if uid.strip()]
