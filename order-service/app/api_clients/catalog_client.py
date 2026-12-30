import httpx



class CatalogClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_product(self, product_id: str) -> dict:
        response = httpx.get(f'{self.base_url.rstrip("/")}/{product_id}')
        response.raise_for_status()
        return response.json()


