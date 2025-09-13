Feature: Book API Testing
  As a trading system user
  I want to verify the Book API functionality
  To ensure reliable market data delivery

  Background:
    Given I connect to the WebSocket API

  @snapshot
  Scenario Outline: <case_name>
    When I subscribe to channel with parameters
      | method    | channel                        | book_subscription_type   | book_update_frequency   |
      | subscribe | book.<instrument_name>.<depth> | <book_subscription_type> | <book_update_frequency> |
    Then I should receive a valid snapshot response
    And The snapshot should contain <depth> levels of bids and asks
    Examples:
      | case_name                      | instrument_name | depth | book_subscription_type | book_update_frequency |
      | Default snapshot subscription  | BTCUSD-PERP     | 10    |                        |                       |
      | Explicit snapshot subscription | BTCUSD-PERP     | 10    | SNAPSHOT               | 100                   |
      | Explicit snapshot subscription | BTCUSD-PERP     | 50    | SNAPSHOT               | 500                   |
      | test delta update subscription | BTCUSD-PERP     | 10    | SNAPSHOT_AND_UPDATE    | 10                    |


  @delta
  Scenario Outline: <case_name>
    When I subscribe to channel with parameters
      | method    | channel                        | book_subscription_type   | book_update_frequency   |
      | subscribe | book.<instrument_name>.<depth> | <book_subscription_type> | <book_update_frequency> |
    Then I should receive a valid snapshot response
    And I should receive a valid delta update within 2 seconds

    Examples:
      | case_name                                | instrument_name | depth | book_subscription_type | book_update_frequency |
      | Delta subscription (SNAPSHOT_AND_UPDATE) | BTCUSD-PERP     | 10    | SNAPSHOT_AND_UPDATE    | 10                    |


  @Demo
  Scenario Outline: <case_name>
    When I subscribe to channel with parameters
      | method    | channel                        |
      | subscribe | book.<instrument_name>.<depth> |
    Then I should receive an error message <error_msg>
    Examples:
      | case_name                                       | instrument_name | depth |error_msg|
      | Invalid depth parameter with default parameters | BTCUSD-PERP     | 25    |Invalid depth|
      | Invalid id_instrument with default parameters   | INVALID-PAIR    | 10    |Unknown symbol|


