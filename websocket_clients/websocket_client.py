import json
import time
from websocket import WebSocketApp, WebSocketConnectionClosedException
from config.config import config

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class WebSocketClient:
    def __init__(self, base_url: str):
        self.ws_thread = None
        self.base_url = base_url
        self.ws = None
        self.connected = False
        self.messages = []
        self.subscriptions = {}

        if not self.base_url.startswith('ws'):
            self.get_api_config(self.base_url)

    def get_api_config(self, api_name):
        logger.info(f"api_name: {api_name}")
        api_info = config.get(api_name)
        logger.info(f"api_info: {api_info}")
        if api_info and 'url' in api_info:
            self.base_url = api_info['url']
        else:
            self.base_url = api_info

    def connect(self):
        def on_message(ws, message):
            msg = json.loads(message)
            self.messages.append(msg)

            if 'result' in msg and 'subscription' in msg['result']:
                sub = msg['result']['subscription']
                self.subscriptions[sub] = msg['result']

        def on_error(ws, error):
            logger.info(f"WebSocket Error: {error}")

        def on_close(ws, close_status_code, close_msg):
            self.connected = False
            logger.info("WebSocket Closed")

        def on_open(ws):
            self.connected = True
            logger.info("WebSocket Connected")

        self.ws = WebSocketApp(
            self.base_url,
            on_open=on_open,
            on_message=on_message,
            on_error=on_error,
            on_close=on_close
        )

        import threading
        self.ws_thread = threading.Thread(target=self.ws.run_forever)
        self.ws_thread.daemon = True
        self.ws_thread.start()

        timeout = 10
        start_time = time.time()
        while not self.connected and (time.time() - start_time) < timeout:
            time.sleep(0.1)

        if not self.connected:
            raise ConnectionError(f"Failed to connect to WebSocket at {self.base_url}")

    def send(self, message):
        # Check if connected before sending
        if not self.connected or not self.ws:
            # Try to reconnect
            try:
                self.connect()
            except Exception as e:
                raise ConnectionError(f"WebSocket not connected and reconnection failed: {str(e)}")

        if not self.connected:
            raise ConnectionError("WebSocket not connected")

        try:
            self.ws.send(json.dumps(message))
        except WebSocketConnectionClosedException:
            self.connected = False
            raise ConnectionError("WebSocket connection was closed")

    def receive(self, timeout=5, filter_fn=None):
        start_time = time.time()
        while time.time() - start_time < timeout:
            for i, msg in enumerate(self.messages):
                if filter_fn is None or filter_fn(msg):
                    return self.messages.pop(i)
            time.sleep(0.1)
        return None

    def close(self):
        if self.ws:
            self.ws.close()
            self.ws_thread.join(timeout=5)
            self.connected = False