@endpoint(authentication) @endpoint(authentication-v1)
Feature: Authentication
  All requests to Datadog’s API must be authenticated. Requests that write
  data require reporting access and require an `API key`. Requests that read
  data require full access and also require an `application key`.  **Note:**
  By default, Datadog API clients send requests to the US1 site
  (`datadoghq.com`). If your organization is on a different [Datadog
  site](https://docs.datadoghq.com/getting_started/site/), set the `DD_SITE`
  environment variable to your site parameter (for example, `datadoghq.eu`),
  or set the site directly in your client configuration. If you use the
  legacy Python (`datadog`) or Ruby (`dogapi`) library, set `DATADOG_HOST`
  to the API URL for your site instead (for example,
  `https://api.datadoghq.eu`).  [Manage your account’s API and application
  keys](https://app.datadoghq.com/organization-settings/) in Datadog, and
  see the [API and Application Keys
  page](https://docs.datadoghq.com/account_management/api-app-keys/) in the
  documentation.

  Background:
    Given an instance of "Authentication" API
    And new "Validate" request

  @skip-validation @team:ddoghq/credentials-management
  Scenario: Validate API key returns "Forbidden" response
    When the request is sent
    Then the response status is 403 OK

  @team:ddoghq/credentials-management
  Scenario: Validate API key returns "OK" response
    Given a valid "apiKeyAuth" key in the system
    When the request is sent
    Then the response status is 200 OK
    And the response "valid" is equal to true
