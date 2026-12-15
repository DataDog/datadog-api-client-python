# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.v2.model.azure_open_ai_integration_accounts_response import (
    AzureOpenAIIntegrationAccountsResponse,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_response import AzureOpenAIIntegrationAccountResponse
from datadog_api_client.v2.model.azure_open_ai_integration_account_create_request import (
    AzureOpenAIIntegrationAccountCreateRequest,
)
from datadog_api_client.v2.model.azure_open_ai_integration_account_update_request import (
    AzureOpenAIIntegrationAccountUpdateRequest,
)


class AzureOpenAIIntegrationApi:
    """
    Manage your Datadog Azure OpenAI integration accounts and account resources
    directly through the Datadog API. See the
    `Azure OpenAI integration page <https://docs.datadoghq.com/integrations/azure-openai/>`_ for
    more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_azure_open_ai_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AzureOpenAIIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/azure-openai/accounts",
                "operation_id": "create_azure_open_ai_integration_account",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AzureOpenAIIntegrationAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_azure_open_ai_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/azure-openai/accounts/{account_id}",
                "operation_id": "delete_azure_open_ai_integration_account",
                "http_method": "DELETE",
                "version": "v2",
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

        self._get_azure_open_ai_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AzureOpenAIIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/azure-openai/accounts/{account_id}",
                "operation_id": "get_azure_open_ai_integration_account",
                "http_method": "GET",
                "version": "v2",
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

        self._list_azure_open_ai_integration_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (AzureOpenAIIntegrationAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/azure-openai/accounts",
                "operation_id": "list_azure_open_ai_integration_accounts",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_azure_open_ai_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (AzureOpenAIIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/azure-openai/accounts/{account_id}",
                "operation_id": "update_azure_open_ai_integration_account",
                "http_method": "PATCH",
                "version": "v2",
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
                    "openapi_types": (AzureOpenAIIntegrationAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_azure_open_ai_integration_account(
        self,
        body: AzureOpenAIIntegrationAccountCreateRequest,
    ) -> AzureOpenAIIntegrationAccountResponse:
        """Create an Azure OpenAI integration account.

        Create an Azure OpenAI integration account.

        :type body: AzureOpenAIIntegrationAccountCreateRequest
        :rtype: AzureOpenAIIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_azure_open_ai_integration_account_endpoint.call_with_http_info(**kwargs)

    def delete_azure_open_ai_integration_account(
        self,
        account_id: str,
    ) -> None:
        """Delete an Azure OpenAI integration account.

        Delete an Azure OpenAI integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._delete_azure_open_ai_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_azure_open_ai_integration_account(
        self,
        account_id: str,
    ) -> AzureOpenAIIntegrationAccountResponse:
        """Get an Azure OpenAI integration account.

        Get an Azure OpenAI integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: AzureOpenAIIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._get_azure_open_ai_integration_account_endpoint.call_with_http_info(**kwargs)

    def list_azure_open_ai_integration_accounts(
        self,
    ) -> AzureOpenAIIntegrationAccountsResponse:
        """List Azure OpenAI integration accounts.

        List Azure OpenAI integration accounts.

        :rtype: AzureOpenAIIntegrationAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_azure_open_ai_integration_accounts_endpoint.call_with_http_info(**kwargs)

    def update_azure_open_ai_integration_account(
        self,
        account_id: str,
        body: AzureOpenAIIntegrationAccountUpdateRequest,
    ) -> AzureOpenAIIntegrationAccountResponse:
        """Update an Azure OpenAI integration account.

        Update an Azure OpenAI integration account. Only the fields provided are changed.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :type body: AzureOpenAIIntegrationAccountUpdateRequest
        :rtype: AzureOpenAIIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        kwargs["body"] = body

        return self._update_azure_open_ai_integration_account_endpoint.call_with_http_info(**kwargs)
