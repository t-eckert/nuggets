import os
import random

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from quotes import QUOTES

app = App(token=os.environ["SLACK_BOT_TOKEN"])


def format_quote(quote: dict) -> str:
    text = quote["text"]
    speaker = quote["speaker"]
    return f"> _{text}_\n>\n> \u2014 *{speaker}*, Foundation (Isaac Asimov)"


@app.event("app_mention")
def handle_mention(event, say):
    quote = random.choice(QUOTES)
    say(format_quote(quote))


if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    handler.start()
