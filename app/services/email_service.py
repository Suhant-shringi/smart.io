import httpx

EMAIL_API_URL = "https://emailvalidation.abstractapi.com/v1/"

async def verify_email(email: str, api_key: str) -> bool:
    async with httpx.AsyncClient(timeout=5) as client:
        response = await client.get(
            EMAIL_API_URL,
            params={"api_key": api_key, "email": email}
        )

    if response.status_code != 200:
        return False

    data = response.json()
    return data["is_valid_format"]["value"]
