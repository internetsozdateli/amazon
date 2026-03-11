from config.settings import Settings
from amazon.auth import AmazonAuth
import aiohttp
import json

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

    async def create_offer(
        self,
        asin: str,
        sku: str,
        price: float,
        description: str,
        quantity: int = 1,
        currency: str = "EUR",
    ):
        """
        Creates a new offer (listing) for a book on Amazon.

        Args:
            asin: The ASIN of the product to list
            sku: Your seller SKU for this product
            price: The selling price
            description: Product description/condition note
            quantity: Number of items available (default: 1)
            currency: Currency code (default: EUR for EU marketplace)

        Returns:
            Response from Amazon API
        """
        token = await self.auth.get_access_token()

        headers = {
            "x-amz-access-token": token,
            "Content-Type": "application/json",
        }

        base_url = (
            "https://sandbox.sellingpartnerapi-na.amazon.com"
            if self.settings.AMAZON_SANDBOX
            else "https://sellingpartnerapi-eu.amazon.com"
        )


        # Using Listings Items API to create/update a listing
        url = f"{base_url}/listings/2021-08-01/items/{self.settings.AMAZON_SELLER_ID}/{sku}?includedData=issues&marketplaceIds={self.settings.AMAZON_MARKETPLACE_ID}"

        data = {
            "merchant_suggested_asin": [
                {
                    "value": asin,
                    "marketplace_id": self.settings.AMAZON_MARKETPLACE_ID
                }
            ],
            "condition_type": [
                {
                    "value": "new_new",
                    "marketplace_id": self.settings.AMAZON_MARKETPLACE_ID
                }
            ],
            "fulfillment_availability": [
                {
                    "fulfillment_channel_code": "DEFAULT",
                    "quantity": quantity
                }
            ],
            "merchant_shipping_group": [
                {
                    "value": "my shipping group",
                    "marketplace_id": self.settings.AMAZON_MARKETPLACE_ID
                }
            ],
            "purchasable_offer": [
                {
                    "currency": currency,
                    "marketplace_id": self.settings.AMAZON_MARKETPLACE_ID,
                    "our_price": [
                        {
                            "schedule": [
                                {
                                    "value_with_tax": price
                                }
                            ]
                        }
                    ]
                }
            ]
        }

        # Build the request body for creating a listing
        body = {
            "productType": "ABIS_BOOK",
            "requirement": "LISTING_OFFER_ONLY",
            "attributes": data
        }

        # Add shipping template if configured
        # if self.settings.AMAZON_SHIPPING_TEMPLATE_ID:
        #     body["attributes"]["shipping_template_id"] = [self.settings.AMAZON_SHIPPING_TEMPLATE_ID]

        # Add ASIN if we have it (for matching to existing catalog)
        # if asin:
        #     body["attributes"]["asin"] = [asin]

        async with aiohttp.ClientSession() as session:
            async with session.put(
                url,
                headers=headers,
                json=body,
            ) as resp:
                return await resp.json()

    async def get_listing_item(self, sku: str):
        """
        Retrieves information about a listing item from Amazon.

        Args:
            sku: Your seller SKU for this product

        Returns:
            Response from Amazon API with listing details
        """
        token = await self.auth.get_access_token()

        headers = {
            "x-amz-access-token": token,
        }

        base_url = (
            "https://sandbox.sellingpartnerapi-na.amazon.com"
            if self.settings.AMAZON_SANDBOX
            else "https://sellingpartnerapi-eu.amazon.com"
        )

        url = f"{base_url}/listings/2021-08-01/items/{self.settings.AMAZON_SELLER_ID}/{sku}?includedData=productTypes&marketplaceIds={self.settings.AMAZON_MARKETPLACE_ID}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                return await resp.json()
