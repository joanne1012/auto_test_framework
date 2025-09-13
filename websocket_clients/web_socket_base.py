import websocket
import json
from typing import Dict, Any, Optional, Callable
from config.config import config
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class BaseWebSocketClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.ws = None

        if not self.base_url.startswith('ws'):
            self.get_api_config(self.base_url)

    def get_api_config(self, api_name):
        logger.info(f"api_name: {api_name}")
        api_info = config.get(api_name)
        logger.info(f"api_info: {api_info}")
        self.base_url = api_info.get('url')

    def connect(self):
        try:
            self.ws = websocket.create_connection(
                self.base_url,
            )
            return True
        except Exception as e:
            logger.info(f"Failed to connect to WebSocket: {e}")
            return False

    def disconnect(self):
        if self.ws:
            self.ws.close()
            self.ws = None

    def send_message(self, message: str or dict):
        if not self.ws:
            raise Exception("WebSocket not connected. Call connect() first.")

        if isinstance(message, dict):
            message = json.dumps(message)

        self.ws.send(message)

    def receive_message(self, timeout: Optional[int] = None):
        if not self.ws:
            raise Exception("WebSocket not connected. Call connect() first.")

        if timeout:
            self.ws.settimeout(timeout)

        return self.ws.recv()

    def send_and_receive(self, message: str or dict, timeout: Optional[int] = None):
        self.send_message(message)
        return self.receive_message(timeout)

    def on_message(self, callback: Callable[[str], None]):
        if not self.ws:
            raise Exception("WebSocket not connected. Call connect() first.")

        self.ws.on_message = callback

    def on_error(self, callback: Callable[[Exception], None]):
        if not self.ws:
            raise Exception("WebSocket not connected. Call connect() first.")

        self.ws.on_error = callback

    def on_close(self, callback: Callable[[], None]):
        if not self.ws:
            raise Exception("WebSocket not connected. Call connect() first.")

        self.ws.on_close = callback

    def is_connected(self):
        return self.ws is not None and not self.ws.connected

    def get_base_url(self):
        return self.base_url


