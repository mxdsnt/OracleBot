# OracleBot

A simple Telegram bot that randomly delivers quotes, jokes, and interesting facts.

**[Open the bot in Telegram](https://t.me/oracle_something_bot)**

## Features

- Four content categories:
  - Quotes
  - Jokes
  - Interesting facts
  - Unpleasant facts
- Random content selection
- Anti-repeat mechanism: the same item won't be shown twice in a row to the same user within a category.
- Content stored in separate JSON files.
- Easy content updates without changing the bot's source code.

## Tech Stack

- Python
- aiogram 3
- Telegram Bot API
- JSON

## Project Structure

```text
OracleBot/
├── bot.py
├── requirements.txt
├── .gitignore
└── content/
    ├── quotes.json
    ├── jokes.json
    ├── facts.json
    └── unpleasant_facts.json
```

## Deployment

The bot is deployed on [Railway](https://railway.com/) and uses long polling to receive Telegram updates.

## About

Oracle Bot is a personal pet project built to practice Python basics, Telegram Bot API integration, content management, and deployment.
