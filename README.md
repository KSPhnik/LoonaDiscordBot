# Loona Discord Bot

A modular Discord moderation and server management bot built with Python and `disnake`.

## Features

* **Moderation (`cogs/Moderation.py`):** Kick, ban, unban, timeout (up to 28 days), bulk message purge, and role management (`give_role`, `take_role`, `modify_role`) with role hierarchy validation and global error handling.
* **Server Automation (`cogs/General.py` & `main.py`):** Per-guild configuration stored in SQLite (`guild_settings`) for automatic role assignment on member join and server boost, plus welcome/boost announcements.
* **Dynamic Help & Info (`cogs/General.py`):** Auto-generated paginated `/help` command filtered by user permissions, user avatar viewer, and bot status overview.
* **Utilities (`cogs/Utility.py`):** Detailed embed reports for server, member, role, and channel statistics (`server_info`, `user_info`, `role_info`, `channel_info`).

## Tech Stack

* **Language:** Python 3.11+
* **Framework:** [disnake](https://disnake.dev)
* **Database:** SQLite (`sqlite3`)
* **Environment & Deployment:** `python-dotenv`, Docker

## Getting Started

### Prerequisites

* Python 3.11 or higher
* A Discord Bot Token from the [Discord Developer Portal](https://discord.com) with **Server Members Intent** enabled.

### Local Setup

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd LoonaDiscordBot
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and paste your `DISCORD_TOKEN`.

5. Run the bot:
   ```bash
   python main.py
   ```

## Running with Docker

1. Build the image:
```bash
docker build -t loona-bot .
```

2. Run the container:

**Linux / macOS:**
```bash
docker run -d --env-file .env -v "\$(pwd)/data:/app/data" --name loona-bot loona-bot
```

**Windows (PowerShell):**
```powershell
docker run -d --env-file .env -v "\${PWD}/data:/app/data" --name loona-bot loona-bot
```