
import httpx
from logging_config import logger


async def fetch_external_data():
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(
                "https://jsonplaceholder.typicode.com/posts/1"
            )

            response.raise_for_status()

            logger.info("External API request successful")

            return response.json()

    except httpx.TimeoutException:
        logger.error("External API request timed out")
        return {"error": "External service took too long to respond"}

    except httpx.HTTPStatusError as error:
        logger.error(
            "External API returned HTTP status %s",
            error.response.status_code
        )
        return {"error": "External service returned an error"}

    except httpx.RequestError:
        logger.error("Could not connect to external API")
        return {"error": "External service is unavailable"}
