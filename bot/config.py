import os

from dotenv import load_dotenv


load_dotenv()


class Settings:
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    supabase_url: str = os.getenv("SUPABASE_URL", "")
    supabase_key: str = os.getenv("SUPABASE_KEY", "")

    @classmethod
    def validate(cls) -> None:
        missing = []
        if not cls.telegram_bot_token:
            missing.append("TELEGRAM_BOT_TOKEN")
        if not cls.supabase_url:
            missing.append("SUPABASE_URL")
        if not cls.supabase_key:
            missing.append("SUPABASE_KEY")

        if missing:
            raise ValueError(
                "Missing required environment variables: " + ", ".join(missing)
            )
