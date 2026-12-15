# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_accounts_response import (
    AnthropicUsageAndCostsIntegrationAccountsResponse,
)
from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_response import (
    AnthropicUsageAndCostsIntegrationAccountResponse,
)
from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_create_request import (
    AnthropicUsageAndCostsIntegrationAccountCreateRequest,
)
from datadog_api_client_integrations.v2.model.anthropic_usage_and_costs_integration_account_update_request import (
    AnthropicUsageAndCostsIntegrationAccountUpdateRequest,
)
from datadog_api_client_integrations.version import __version__

_USER_AGENT = package_user_agent("integrations", __version__)


class AnthropicUsageAndCostsIntegrationApi:
    """
    Manage your Datadog Anthropic Usage and Costs integration accounts and account resources
    directly through the Datadog API. See the
    `Anthropic Usage and Costs integration page <https://docs.datadoghq.com/integrations/anthropic-usage-and-costs/>`_ for
    more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_anthropic_usage_and_costs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AnthropicUsageAndCostsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/anthropic-usage-and-costs/accounts",
                "operation_id": "create_anthropic_usage_and_costs_integration_account",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AnthropicUsageAndCostsIntegrationAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_anthropic_usage_and_costs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/anthropic-usage-and-costs/accounts/{account_id}",
                "operation_id": "delete_anthropic_usage_and_costs_integration_account",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "account_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_anthropic_usage_and_costs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AnthropicUsageAndCostsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/anthropic-usage-and-costs/accounts/{account_id}",
                "operation_id": "get_anthropic_usage_and_costs_integration_account",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "account_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "account_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_anthropic_usage_and_costs_integration_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (AnthropicUsageAndCostsIntegrationAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/anthropic-usage-and-costs/accounts",
                "operation_id": "list_anthropic_usage_and_costs_integration_accounts",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_anthropic_usage_and_costs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AnthropicUsageAndCostsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/anthropic-usage-and-costs/accounts/{account_id}",
                "operation_id": "update_anthropic_usage_and_costs_integration_account",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "account_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AnthropicUsageAndCostsIntegrationAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_anthropic_usage_and_costs_integration_account(
        self,
        body: AnthropicUsageAndCostsIntegrationAccountCreateRequest,
    ) -> AnthropicUsageAndCostsIntegrationAccountResponse:
        """Create an Anthropic Usage and Costs account.

        Create an Anthropic Usage and Costs integration account.

        :type body: AnthropicUsageAndCostsIntegrationAccountCreateRequest
        :rtype: AnthropicUsageAndCostsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_anthropic_usage_and_costs_integration_account_endpoint.call_with_http_info(**kwargs)

    def delete_anthropic_usage_and_costs_integration_account(
        self,
        account_id: str,
    ) -> None:
        """Delete an Anthropic Usage and Costs account.

        Delete an Anthropic Usage and Costs integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._delete_anthropic_usage_and_costs_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_anthropic_usage_and_costs_integration_account(
        self,
        account_id: str,
    ) -> AnthropicUsageAndCostsIntegrationAccountResponse:
        """Get an Anthropic Usage and Costs account.

        Get an Anthropic Usage and Costs integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: AnthropicUsageAndCostsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._get_anthropic_usage_and_costs_integration_account_endpoint.call_with_http_info(**kwargs)

    def list_anthropic_usage_and_costs_integration_accounts(
        self,
    ) -> AnthropicUsageAndCostsIntegrationAccountsResponse:
        """List Anthropic Usage and Costs accounts.

        List Anthropic Usage and Costs integration accounts.

        :rtype: AnthropicUsageAndCostsIntegrationAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_anthropic_usage_and_costs_integration_accounts_endpoint.call_with_http_info(**kwargs)

    def update_anthropic_usage_and_costs_integration_account(
        self,
        account_id: str,
        body: AnthropicUsageAndCostsIntegrationAccountUpdateRequest,
    ) -> AnthropicUsageAndCostsIntegrationAccountResponse:
        """Update an Anthropic Usage and Costs account.

        Update an Anthropic Usage and Costs integration account. Only the fields provided are changed.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :type body: AnthropicUsageAndCostsIntegrationAccountUpdateRequest
        :rtype: AnthropicUsageAndCostsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        kwargs["body"] = body

        return self._update_anthropic_usage_and_costs_integration_account_endpoint.call_with_http_info(**kwargs)
