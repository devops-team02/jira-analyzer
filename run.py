from app import create_app
from flask_apscheduler import APScheduler
from webhook import send_webhook_message
from generate_feedback import generate_feedback
from pull_board import pull_jira_board
import os
import sys
import asyncio


app = create_app()
scheduler = APScheduler()


def send_report():
    with app.app_context():
        board = asyncio.run(pull_jira_board(os.environ["JIRA_BOARD_ID"].strip()))
        feedback = generate_feedback(board)
        send_webhook_message(str(feedback), os.getenv('WEBHOOK_URL'))
        print("triggered report task")

scheduler.add_job(
        id='daily_job',
        func=send_report,
        trigger='cron',
        hour='9,20',
        minute=0,
        timezone='Europe/Kyiv'
    )

def create_app():
   return app

if __name__ == "__main__":
    if "--once" in sys.argv:
        send_report()
    else:
        from waitress import serve
        scheduler.init_app(app)
        scheduler.start()
        serve(app, host="0.0.0.0", port=5000)
