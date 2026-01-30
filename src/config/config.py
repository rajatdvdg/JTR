import os
from dotenv import load_dotenv

load_dotenv(".env.dev")

BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

if not BASE_URL:
    raise Exception("BASE_URL not set")
