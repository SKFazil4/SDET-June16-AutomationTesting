Feature: Sauce Demo Login Page
  Scenario: User Logs into Sauce Demo Application
    Given the user navigate to the Login Page
    When the user logs in with "<username>"
    And the user clicks on submit
    Then the user should see "<expected>"
  Examples:
  | username        | expected    |
  | standard_user   | Products    |
  | locked_out_user | Epic sadface |