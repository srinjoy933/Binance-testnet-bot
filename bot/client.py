import time
import hmac
import hashlib
import requests
import logging

logger = logging.getLogger("trading_bot")

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, base_url="https://demo-fapi.binance.com"):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def post_order(self, params: dict) -> dict:
        endpoint = "/fapi/v1/order"
        
        # Add timestamp required by Binance
        params['timestamp'] = int(time.time() * 1000)
        
        # Format query string and sign
        query_string = '&'.join([f"{k}={v}" for k, v in params.items()])
        signature = self._generate_signature(query_string)
        
        url = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"
        
        logger.info(f"Sending POST to {endpoint} | Params: {params}")
        
        try:
            response = self.session.post(url)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Order Successful | Response: {data}")
            return data
            
        except requests.exceptions.HTTPError as e:
            error_details = e.response.text
            logger.error(f"API HTTP Error {e.response.status_code}: {error_details}")
            raise Exception(f"Binance API Error: {error_details}")
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Request Failed: {e}")
            raise Exception(f"Network Error: {str(e)}")