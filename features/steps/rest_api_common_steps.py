import json
import logging
from behave import given, when, then
from api_clients.base_client import BaseAPIClient
from utils.json_format_util import JSONFormatUtil

logger = logging.getLogger(__name__)

CONSTANT_FIXED_API_FIELDS = ['api_name', 'params', 'json', 'data', 'headers']

@given('the api is available {api_name}')
def step_the_api_is_available(context, api_name):
    logger.info(f'test api is available {api_name}')
    api_client = BaseAPIClient(f'{api_name}')
    response = api_client.request()
    assert response.status_code != 400, \
        f"Expected status code not 400, got {response.status_code}"

@when('test api-demo')
def test_baidu(context):
    api_client = BaseAPIClient('https://www.baidu.com/')
    response = api_client.request()
    context.response = response


@when('send api request in config')
def step_send_api_request_in_config(context):
    for row in context.table:
        headers = context.headers if 'headers' in context else {}
        api_client = BaseAPIClient(row['api_name'], headers)

        if row['json']:
            payload_data = row['json']
            if payload_data.endswith('.json'):
                with open(payload_data, 'r') as f:
                    payload = json.load(f)
                    response = api_client.request(json=payload)
            else:
                response = api_client.request(json=payload)

        elif row['data']:
            payload = row['data']
            response = api_client.request(data=payload)
        elif row['params']:
            payload = row['params']
            response = api_client.request(params=payload)
        context.response = response
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.json()}")
        api_client.session.close()

@when('send get request with params')
def step_send_get_request_with_params(context):
    for row in context.table:
        headers = context.headers if 'headers' in context else {}
        api_client = BaseAPIClient(row['api_name'], headers)
        if row.get('params'):
            payload = row['params']
            response = api_client.request(params=payload)
        else:
            row_data = {key: value for key, value in row.items() if key not in CONSTANT_FIXED_API_FIELDS}
            response = api_client.request(params=row_data)

        context.response = response
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.json()}")
        api_client.session.close()

@when('call api with json format')
def step_call_api_with_json_format(context):
    for row in context.table:
        headers = context.headers if 'headers' in context else {}
        api_client = BaseAPIClient(row['api_name'],headers)
        payload_format="test_data/json_format_common.json"
        if row['json']:
            payload_format = row['json']
        row_data = {key: value for key, value in row.items() if key not in CONSTANT_FIXED_API_FIELDS}
        formatter = JSONFormatUtil(payload_format)
        payload = formatter.generate_json(row_data)
        response = api_client.request(json=payload)
        context.response = response
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.json()}")
        api_client.session.close()

@then('verify response status code is {status_code:d}' )
def step_verify_response_status_code(context, status_code):
    assert context.response.status_code == int(status_code), \
        f"Expected status code {status_code}, got {context.response.status_code}"
    logger.info(f"Expected status code {status_code}, got {context.response.status_code}")

@then('verify response contains {key} with value {value}')
def step_verify_response_contains_key_with_value(context, key, value):
    assert key in context.response.json(), \
        f"Expected key '{key}' not found in response"
    logger.info(f"Expected key '{key}' not found in response")
    assert context.response.json()[key] == value, \
        f"Expected value '{value}' for key '{key}', got '{context.response.json()[key]}'"
    logger.info(f"Expected value '{value}' for key '{key}', got '{context.response.json()[key]}'")
    logger.info(f"✓ Test passed: {key} = {value}")

@then('verify response data list size is {count:d}')
def step_verify_response_data_list_size(context, count):
    assert len(context.response.json()) == int(count), \
        f"Expected list size {count}, got {len(context.response.json())}"
    logger.info(f"Expected list size {count}, got {len(context.response.json())}")

@then('verify response data list size is {count:d} for path {json_path}')
def step_verify_response_data_list_size_for_path(context, count, json_path):
    assert len(context.response.json()[json_path]) == int(count), \
        f"Expected list size {count}, got {len(context.response.json()[json_path])}"
    logger.info(f"Expected list size {count}, got {len(context.response.json()[json_path])}")


