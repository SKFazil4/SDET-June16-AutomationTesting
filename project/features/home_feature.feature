Feature: Sauce Demo Home Page
  Background:
    Given the user logs into the application

  Scenario: User Reset App State
    When the user adds the items into cart
    And the user click on the reset button
    Then the cart value should be empty

  Scenario: User Chooses Price Low to High
    When the user selects "Price (low to high)" option
    Then the items should be sorted in ascending

  Scenario: User Chooses Price High to Low
    When the user selects "Price (high to low)" option
    Then the items should be sorted in descending

  Scenario: E2E Flow
    When the user adds the items into cart
    And the user goes into cart
    And the user selects checkout
    And user fills details
    And user clicks finish
    Then the checkout complete page should be visible