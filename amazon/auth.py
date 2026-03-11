from config.settings import Settings
import aiohttp
import time

class AmazonAuth:
    def __init__(self):
        self.settings = Settings()
        self.access_token = None
        self.expires_at = 0

    async def get_access_token(self):
        if self.access_token and time.time() < self.expires_at:
            return self.access_token

        url = "https://api.amazon.com/auth/o2/token"
        payload = {
            "grant_type": "refresh_token",
            "refresh_token": self.settings.AMAZON_REFRESH_TOKEN,
            "client_id": self.settings.AMAZON_CLIENT_ID,
            "client_secret": self.settings.AMAZON_CLIENT_SECRET,
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=payload) as resp:
                data = await resp.json()

        self.access_token = data["access_token"]
        self.expires_at = time.time() + data["expires_in"] - 60
        return self.access_token
