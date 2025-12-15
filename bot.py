import os

import requests
from dotenv import load_dotenv

load_dotenv()


class MessageSender:
    bot_key = os.getenv("BOT_KEY")
    chat_id = os.getenv("CHAT_ID")
    text_file = "checked_domains.txt"

    @property
    def url(self) -> str:
        return f"https://api.telegram.org/bot{self.bot_key}/sendMessage"

    def exec(self) -> None:
        file_content = self.get_file_content()
        message = self.construct_message(file_content)
        requests.post(self.url, data=message)

    def get_file_content(self) -> str:
        with open(self.text_file, "r", encoding="utf-8") as file:
            content = file.read()
        return content

    def construct_message(self, content: str) -> dict[str, str]:
        return {"chat_id": self.chat_id, "text": content}


if __name__ == "__main__":
    MessageSender().exec()
