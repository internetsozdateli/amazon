import asyncio

from config.settings import Settings
from amazon.api_client import AmazonApiClient

async def app_start():
    # Загружаем настройки (Singleton)
    settings = Settings()
    print("Settings loaded:", settings)

    # Пример: создаём Amazon API клиент
    amazon = AmazonApiClient()

    # Пример запроса — можно заменить на sync_service.run()
    try:
        result = await amazon.get_catalog_item("9785389092075")
        print("Amazon API response:", result)
    except Exception as e:
        print("Error during Amazon request:", e)


if __name__ == "__main__":
    asyncio.run(app_start())
