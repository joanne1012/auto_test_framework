import requests
from typing import Dict, Any, Optional
from config.config import config
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


class BaseAPIClient:
    def __init__(self, base_url: str, headers: Optional[Dict] = None):
        self.method = None
        self.base_url = base_url
        self.session = requests.Session()

        if not self.base_url.startswith('http'):
            self.get_api_config(self.base_url)

        if headers:
            self.session.headers.update(headers)

    def get_api_config(self, api_name):
        logger.info(f"api_name: {api_name}")
        api_info = config.get(api_name)
        logger.info(f"api_info: {api_info}")
        self.base_url = api_info.get('url')
        self.session = requests.Session()

        self.method = api_info.get('method')
        headers = api_info.get('headers')
        if headers:
            self.session.headers.update(headers)


    def request(self,  **kwargs):
        if self.method is None :
            self.method = 'GET'
            if  kwargs.get('data') is not None or kwargs.get('json') is not None :
                self.method = 'POST'
        response = self.session.request(self.method, self.base_url, **kwargs)
        response.raise_for_status()
        return response

    def _request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.base_url}"
        if endpoint:
            url = f"{self.base_url}/{endpoint}"
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        return response

    def get(self, endpoint: str, params: Optional[Dict] = None):
        return self._request('GET', endpoint, params=params)

    def post(self, endpoint: str, data: Optional[Dict] = None):
        return self._request('POST', endpoint, json=data)

    def put(self, endpoint: str, data: Optional[Dict] = None):
        return self._request('PUT', endpoint, json=data)

    def delete(self, endpoint: str):
        return self._request('DELETE', endpoint)

    def get_base_url(self):
        return self.base_url

    def get_method(self):
        return self.method

    def get_headers(self):
        return self.session.headers

    def update_headers(self, headers: Dict[str, str]):
        self.session.headers.update(headers)

if __name__ == '__main__':
    client = BaseAPIClient('testAPIs.ship_order')
    client.request()