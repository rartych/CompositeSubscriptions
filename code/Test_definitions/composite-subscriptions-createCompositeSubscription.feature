# composite-subscriptions-createCompositeSubscription
Feature: Composite Subscriptions API, vwip - Operation createCompositeSubscription

  # This draft scenario records the composite request contract only.
  # Cross-domain PoC fixtures and instance checks are maintained in workspace tests.

  Background: Composite subscription setup
    Given an environment at "apiRoot"
    And the resource "/composite-subscriptions/vwip/subscriptions"
    And the header "Authorization" is set to a valid access token
    And the request body is compliant with the OAS schema at "#/components/schemas/SubscriptionRequest"

  @composite_subscriptions_01.1_request_contract
  Scenario: A composite subscription request is accepted by its declared schema
    When the HTTP "POST" request is sent
    Then the response status is "201" or "202"
