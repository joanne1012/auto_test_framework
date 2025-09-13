import requests
from behave import given, when, then


@given('the API endpoint is set to "{url}"')
def step_set_api_endpoint(context, url):
    context.api_url = url  # Store the URL in the context for later use


@when('I send a GET request with instrument name "{instrument}" and interval "{interval}"')
def step_send_get_request(context, instrument, interval):
    params = {
        'instrument_name': instrument,
        'interval': interval
    }
    context.response = requests.get(context.api_url, params=params)  # Send GET request with parameters


@then('the response status code should be {status_code}')
def step_check_status_code(context, status_code):
    assert context.response.status_code == int(status_code), \
        f"Expected status code {status_code}, but got {context.response.status_code}"


@then('the response should contain the expected JSON structure')
def step_check_json_structure(context):
    data = context.response.json()
    # Check top-level fields based on the image
    assert 'id' in data, "Response missing 'id' field"
    assert 'method' in data, "Response missing 'method' field"
    assert 'code' in data, "Response missing 'code' field"
    assert 'result' in data, "Response missing 'result' field"

    result = data['result']
    assert 'interval' in result, "Result missing 'interval' field"
    assert 'data' in result, "Result missing 'data' field"
    assert 'instrument_name' in result, "Result missing 'instrument_name' field"

    # Check that 'data' is a list and has at least one item
    assert isinstance(result['data'], list), "'data' field is not a list"
    assert len(result['data']) > 0, "'data' list is empty"


@then('the data fields should be valid')
def step_check_data_fields(context):
    data = context.response.json()
    result = data['result']
    # Check each item in the 'data' array for required fields
    for item in result['data']:
        assert 'o' in item, "Missing 'o' (open) field in data item"
        assert 'h' in item, "Missing 'h' (high) field in data item"
        assert 'l' in item, "Missing 'l' (low) field in data item"
        assert 'c' in item, "Missing 'c' (close) field in data item"
        assert 'v' in item, "Missing 'v' (volume) field in data item"
        assert 't' in item, "Missing 't' (start time) field in data item"

@then('"data" array should have {count} items')
def step_verify_response_data_list_size(context, count):
    data = context.response.json()
    result = data['result']
    assert len(result['data']) == int(count), f"Expected {count} items in 'data' array, but got {len(result['data'])}"
