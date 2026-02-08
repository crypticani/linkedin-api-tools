import requests
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")

def send_linkedin_message(recipient_urn, message_text):
    """
    Sends a message to a LinkedIn user using the v2/messages endpoint.
    
    Args:
        recipient_urn (str): The URN of the recipient (e.g., 'urn:li:person:12345').
        message_text (str): The content of the message to send.
    """
    if not ACCESS_TOKEN:
        print("❌ Error: LINKEDIN_ACCESS_TOKEN not found in .env file.")
        return

    url = "https://api.linkedin.com/v2/messages"
    
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }
    
    payload = {
        "recipients": [
            {
                "person": {
                    "urn": recipient_urn
                }
            }
        ],
        "subject": "Message from API",
        "body": message_text,
        "messageType": "MEMBER_TO_MEMBER"
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 201:
            print("✅ Message sent successfully!")
            print("Response:", response.json())
        else:
            print(f"❌ Failed to send message. Status Code: {response.status_code}")
            print("Response:", response.text)
            
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")

if __name__ == "__main__":
    print("--- LinkedIn Message Sender ---")
    recipient = input("Enter Recipient URN (e.g., urn:li:person:abc123): ").strip()
    message = input("Enter Message Text: ").strip()
    
    if recipient and message:
        send_linkedin_message(recipient, message)
    else:
        print("❌ Error: Recipient URN and Message Text are required.")
