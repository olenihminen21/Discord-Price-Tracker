# Discord-Price-Tracker

Automated Price Tracker & Discord Alert Bot

A lightweight Python bot that monitors product prices on e-commerce websites and sends instant alert notifications to a Discord channel via Webhooks whenever a price drops below a target threshold.

Key Features

• Instant Discord Notifications: Sends formatted alerts with product name, current price, target price, and direct link.
• Customizable Thresholds: Easily set target prices for any tracked item.
• Lightweight & Fast: Built with standard HTTP requests and HTML parsing—easy to schedule via Task Scheduler, Cron, or GitHub Actions.

Tech Stack

• Python 3
• Requests (HTTP requests & Discord Webhook integration)
• BeautifulSoup4 (HTML parsing and price extraction)

How to Run

1. Install dependencies:bash
pip install requests beautifulsoup4
2. Create a Webhook in your Discord channel settings (Edit Channel -> Integrations -> Webhooks).
3. Paste your Webhook URL into WEBHOOK_URL inside hintavahti.py and set your TAVOITEHINTA.
4. Run the script:bash
python hintavahti.py
Use code with caution.
Want a custom price monitor, restock alert bot, or web scraper for a specific website? Feel free to message me!
