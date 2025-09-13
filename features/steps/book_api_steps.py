from behave import *
from websocket_clients.websocket_client import WebSocketClient
from websocket_clients.websocket_verify_helpers import  *
import json
import time
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


CONSTANT_FIXED_API_FIELDS= ["id", "method", "channel"]

@given("I connect to the WebSocket API")
def step_impl(context):
    context.ws_client = WebSocketClient("web_socket.demo_host")


@when('I subscribe to channel with parameters')
def step_impl(context):
    if not context.ws_client.connected:
        context.ws_client.connect()

    for row in context.table:
        subscription_id = row.get("id") if 'id' in row and row.get("id") else 1
        method = row.get("method") if 'method' in row and row.get("method") else "subscribe"
        channel = row.get("channel")
        parameters = {
            key: value for key, value in row.items()
            if key not in CONSTANT_FIXED_API_FIELDS
               and value is not None
               and value != ''
        }

        # add parameters to subscribe message if any
        if parameters:
            subscribe_message = {
                "id": subscription_id,
                "method": method,
                "params": {
                    "channels": [channel],
                    **parameters
                }
            }
        else:
            subscribe_message = {
                "id": subscription_id,
                "method": method,
                "params": {
                    "channels": [channel]
                }
            }

        context.ws_client.send(subscribe_message)
        context.subscription_id = getattr(context, 'subscription_id', 1) + 1
        context.current_channel = channel

@then("I should receive a valid snapshot response")
def step_impl(context):
    def is_snapshot(msg):
        return (
                msg.get("result", {}).get("channel") == "book" and
                msg.get("result", {}).get("subscription") == context.current_channel
        )

    response = context.ws_client.receive(filter_fn=is_snapshot)
    assert response is not None, "No snapshot response received"

    logger.info(response)

    context.snapshot = response
    context.last_sequence = response["result"]["data"][0]["u"]


@then("I should receive a valid delta update within {timeout:d} seconds")
def step_impl(context, timeout):
    def is_delta(msg):
        return (
                msg.get("result", {}).get("channel") == "book.update" and
                msg.get("result", {}).get("subscription") == context.current_channel
        )

    response = context.ws_client.receive(timeout=timeout, filter_fn=is_delta)
    assert response is not None, f"No delta update received within {timeout} seconds"

    context.delta = response

    # Store for further validation
    context.delta = response
    context.last_sequence = response["result"]["data"][0]["u"]


@then("The snapshot should contain {depth:d} levels of bids and asks")
def verify_depth_of_bids_asks(context, depth=10):
    result = context.snapshot["result"]
    data = result["data"][0]

    # Verify depth
    assert result["depth"] == depth, f"Expected depth {depth}, got {result['depth']}"

    # Verify levels count
    validate_orderbook_levels(data["asks"], depth)
    validate_orderbook_levels(data["bids"], depth)

    # Verify order
    validate_orderbook_order(data["asks"], data["bids"])

@then("I should receive an error message {error_msg}")
def step_impl(context, error_msg):
    def is_error(msg):
        return msg.get("code") != 0 and msg.get("message") is not None

    response = context.ws_client.receive(filter_fn=is_error)

    assert response["code"] != 0, "Error code should be non-zero"
    assert error_msg in response["message"], f"Error message should contain '{error_msg}', got: {response['message']}"


@when("I store the last sequence number")
def step_impl(context):
    assert context.last_sequence is not None
    context.stored_sequence = context.last_sequence


@when("I receive a delta update")
def step_impl(context):
    context.execute_steps('''
        Then I should receive a valid delta update within 2 seconds
    ''')

@then("The previous sequence (pu) should match the stored sequence")
def step_impl(context):
    pu = context.delta["result"]["data"][0]["pu"]
    assert pu == context.stored_sequence, \
        f"Previous sequence {pu} doesn't match stored {context.stored_sequence}"

@then("I update the stored sequence with the new u value")
def step_impl(context):
    u = context.delta["result"]["data"][0]["u"]
    assert u > context.stored_sequence, "New sequence should be greater than previous"
    context.stored_sequence = u
    context.last_sequence = u


@then("I should receive an empty delta update")
def step_impl(context):
    context.execute_steps('''
        Then I should receive a valid delta update within 2 seconds
    ''')

    update = context.delta["result"]["data"][0]["update"]
    assert not update.get("asks", []) and not update.get("bids", []), \
        "Expected empty update but got data"

@then("The sequence number should be updated")
def step_impl(context):
    u = context.delta["result"]["data"][0]["u"]
    pu = context.delta["result"]["data"][0]["pu"]

    assert u > context.last_sequence, "Sequence number should increase"
    assert pu == context.last_sequence, "Previous sequence should match last known"
    context.last_sequence = u
