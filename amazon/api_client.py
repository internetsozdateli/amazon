from config.settings import Settings
from amazon.auth import AmazonAuth
import aiohttp

class AmazonApiClient:
    def __init__(self):
        self.settings = Settings()
        self.auth = AmazonAuth()

    async def get_catalog_item(self, isbn: str):
        token = await self.auth.get_access_token()

        headers = {
            "x-amz-access-token": token,
        }

        base_url = (
            "https://sandbox.sellingpartnerapi-na.amazon.com"
            if self.settings.AMAZON_SANDBOX
            else "https://sellingpartnerapi-eu.amazon.com"
        )

        url = f"{base_url}/catalog/2022-04-01/items?identifiers={isbn}&identifiersType=ISBN&marketplaceIds={self.settings.AMAZON_MARKETPLACE_ID}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                return await resp.json()
