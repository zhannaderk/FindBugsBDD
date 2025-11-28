Feature: Add product to shopping cart

  Scenario: Add product to cart from home page
    Given user opens home page
    When user adds product to cart from home page
    Then View cart button becomes visible