from datetime import datetime, timezone

from supabase import Client, create_client


class ProductRepository:
    def __init__(self, supabase_url: str, supabase_key: str) -> None:
        self.client: Client = create_client(supabase_url, supabase_key)

    def save_product(self, query: str, user_id: int, username: str | None) -> dict:
        payload = {
            "query": query,
            "telegram_user_id": user_id,
            "telegram_username": username,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        response = self.client.table("products_queries").insert(payload).execute()
        return response.data[0] if response.data else payload
