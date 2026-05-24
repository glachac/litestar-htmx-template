import httpx,os

base_url = os.environ.get("JSON_PLACEHOLDER_API_URL", "NONE");
print(f"Using JSON_PLACEHOLDER_API_URL: {base_url}")
               
async def fetch_todo():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{base_url}/todos/1")
        r.raise_for_status()
        return r.json()
