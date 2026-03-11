import asyncio

from config.settings import Settings
from amazon.api_client import AmazonApiClient

async def app_start():
    # Загружаем настройки (Singleton)
    settings = Settings()
    print("Settings loaded:", settings)

    # Пример: создаём Amazon API клиент
    amazon = AmazonApiClient()

    # # Пример запроса — можно заменить на sync_service.run()
    # try:
    #     result = await amazon.get_catalog_item("9785389092075")
    #     print("Amazon API response:", result)
    # except Exception as e:
    #     print("Error during Amazon request:", e)

    # Пример создания предложения
    try:
        offer_result = await amazon.create_offer(
            asin="5389092074",
            sku="MY-SKU-001",
            price=999.99,
            description="New product in original packaging",
            quantity=10,
        )
        print("Result:", offer_result)
    except Exception as e:
        print("Error creating offer:", e)

    # Пример получения информации о листинге
    # try:
    #     listing = await amazon.get_listing_item("2T-T7UR-3WWU")
    #     print("Listing item:", listing)
    # except Exception as e:
    #     print("Error getting listing:", e)



if __name__ == "__main__":
    asyncio.run(app_start())
