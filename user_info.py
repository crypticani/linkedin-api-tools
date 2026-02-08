import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}

response = requests.get("https://api.linkedin.com/v2/me", headers=headers)

if response.status_code == 200:
    print("✅ User Info:", response.json())
else:
    print(f"❌ Error: {response.status_code}, {response.text}")
