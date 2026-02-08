import requests
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")

post_url = "https://api.linkedin.com/v2/ugcPosts"

data = {
    "author": "urn:li:person:YOUR_USER_URN",
    "lifecycleState": "PUBLISHED",
    "specificContent": {
        "com.linkedin.ugc.ShareContent": {
            "shareCommentary": {
                "text": "🚀 Excited to share my latest blog on LinkedIn API integration! #LinkedInAPI"
            },
            "shareMediaCategory": "NONE"
        }
    },
    "visibility": {
        "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
    }
}

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

response = requests.post(post_url, headers=headers, json=data)

if response.status_code == 201:
    print("✅ Post Successful!")
else:
    print(f"❌ Post Error: {response.status_code}, {response.text}")
