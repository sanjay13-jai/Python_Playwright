Feature: Order Transaction
  Tests related to order transactions

 Scenario Outline: Verify order success message shown in details page
   Given place the order item with <userName> and <password>
   And the user is on landing page
   When I login to the portal with <userName> and <password>
   And navigate to the order page
   And select the orderId
   Then order message is successfully displayed
   Examples:
     | userName              | password |
     | rahulshetty@gmail.com | Iamking@000   |



