# Discord Cuss Bot 🤖🚫

A Discord bot that tracks swear words and creates daily leaderboards to encourage cleaner chat!

## Features

- 🔍 **Automatically detects** common swear words in messages
- 📊 **Daily tracking** of cuss counts per user  
- 🏆 **6PM Leaderboard** - posts daily rankings automatically
- ⏰ **Midnight reset** - fresh start every day
- 📝 **Manual check** - use `!cussrank` to see current standings
- 💬 **Auto-reply** - responds "chill bro" when cussing detected

## Screenshots
<img width="427" height="144" alt="two" src="https://github.com/user-attachments/assets/4f544e62-a35b-4b06-9ff8-e561d665661f" />

<img width="993" height="227" alt="one" src="https://github.com/user-attachments/assets/32644063-3266-4491-aa73-7a5fa368598d" />

<img width="1089" height="441" alt="three" src="https://github.com/user-attachments/assets/58dac135-c8fc-414a-965e-e45d4c676fc6" />

## Setup

###  Clone & Install
```bash
1.git clone https://github.com/Hyphexx/DiscordBot.git
cd DiscordBot
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

2.Environment Variables
Create a .env file:

env
DISCORD_TOKEN=your_bot_token_here

3.Configure
Update CHANNEL_ID in bot.py with your leaderboard channel ID

Modify cuss_words list to add/remove tracked words

4. Run
bash
python bot.py
Bot Commands
!cussrank - Check today's cussing leaderboard

How It Works
Detection: Scans messages for predefined swear words

Tracking: Counts occurrences per user daily

Response: Replies "chill bro" when cussing detected

Leaderboard: Posts rankings at 6PM daily in specified channel

Reset: Clears counts automatically at midnight

Requirements
Python 3.8+

discord.py

python-dotenv
