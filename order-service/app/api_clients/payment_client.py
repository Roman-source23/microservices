import httpx



class PaymentClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def create_payment(self, order_id: str, user_id: str, amount: str) -> dict:
        json_data = {'order_id': order_id, 'user_id': user_id, 'amount': amount}
        response = httpx.post(f'{self.base_url.rstrip("/")}/payments', json=json_data)
        response.raise_for_status()
        return response.json()


