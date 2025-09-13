Feature: Candlestick API Tests
  Verify the public/get-candlestick API returns correct data


  @demo
  Scenario Outline: <test_name>
    When send get request with params
      | api_name   | instrument_name   | timeframe   | count   | start_ts   | end_ts   |
      | <api_name> | <instrument_name> | <timeframe> | <count> | <start_ts> | <end_ts> |
    Then verify response status code is <status_code>
    And the response should contain the expected JSON structure
    And the data fields should be valid
    And "data" array should have <expected_count> items

    Examples:
      | test_name                  | api_name                 | instrument_name | timeframe | count | start_ts | end_ts | status_code | expected_count |
      | With valid instrument name | testAPIs.candlestick_api | BTCUSD-PERP     | M5        |       |          |        | 200         | 25             |
      | With valid time frame      | testAPIs.candlestick_api | ETHUSD-PERP     | H1        |       |          |        | 200         | 25             |
      | With valid count           | testAPIs.candlestick_api | SOLUSD-PERP     | H1        | 50    |          |        | 200         | 50             |

