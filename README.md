# LinkedIn API Tools

A collection of Python scripts to interact with the LinkedIn API for posting content, sending messages, and retrieving user information.

**Note**: This project uses the official LinkedIn API, not web scraping.

## Prerequisites

- Python 3.x
- A LinkedIn Developer Account with an app created.
- `LINKEDIN_ACCESS_TOKEN` with appropriate permissions (`w_member_social`, `r_liteprofile`, `w_member_social`, etc.)

## Setup

1.  **Clone the repository** (or download the files).
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Environment**:
    - Copy `env.example` to `.env`:
      ```bash
      cp env.example .env
      ```
    - Open `.env` and paste your LinkedIn Access Token:
      ```
      LINKEDIN_ACCESS_TOKEN="your_token_here"
      ```

## Usage

### 1. Check User Info
Verifies your token and retrieves your profile information.
```bash
python user_info.py
```

### 2. Post to LinkedIn
Publishes a text post to your profile.
*Edit `post.py` to change the content before running.*
```bash
python post.py
```

### 3. Send a Message
Sends a direct message to a connection.
```bash
python send_message.py
```
Wrapper will prompt for:
- Recipient URN (e.g., `urn:li:person:123abc456`)
- Message text

## File Structure
- `user_info.py`: Fetches authenticated user's profile.
- `post.py`: Posts a text update to the user's feed.
- `send_message.py`: Interactive script to send DMs.
- `.gitignore`: Ensures sensitive `.env` file is not committed.
