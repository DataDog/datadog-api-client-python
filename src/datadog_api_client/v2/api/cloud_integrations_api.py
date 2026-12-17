# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.v2.model.cloud_integration_accounts_response import CloudIntegrationAccountsResponse
from datadog_api_client.v2.model.cloud_integration_account_response import CloudIntegrationAccountResponse
from datadog_api_client.v2.model.cloud_integration_account_create_request import CloudIntegrationAccountCreateRequest
from datadog_api_client.v2.model.cloud_integration_account_update_request import CloudIntegrationAccountUpdateRequest
from datadog_api_client.v2.model.cloud_integration_schema_response import CloudIntegrationSchemaResponse


class CloudIntegrationsApi:
    """
    Manage your Datadog cloud integration accounts and their configuration schemas.
    Read about cloud integrations at
    https://docs.datadoghq.com/integrations/.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (CloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/accounts",
                "operation_id": "create_cloud_integration_account",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CloudIntegrationAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/accounts/{account_id}",
                "operation_id": "delete_cloud_integration_account",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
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

        self._get_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (CloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/accounts/{account_id}",
                "operation_id": "get_cloud_integration_account",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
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

        self._get_cloud_integration_account_schema_endpoint = _Endpoint(
            settings={
                "response_type": (CloudIntegrationSchemaResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/schema",
                "operation_id": "get_cloud_integration_account_schema",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_cloud_integration_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (CloudIntegrationAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/accounts",
                "operation_id": "list_cloud_integration_accounts",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (CloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/cloud-integration/{integration}/accounts/{account_id}",
                "operation_id": "update_cloud_integration_account",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "integration": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "integration",
                    "location": "path",
                },
                "account_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "account_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CloudIntegrationAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_cloud_integration_account(
        self,
        integration: str,
        body: CloudIntegrationAccountCreateRequest,
    ) -> CloudIntegrationAccountResponse:
        """Create a cloud integration account.

        Create a cloud integration account.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :type body: CloudIntegrationAccountCreateRequest
        :rtype: CloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        kwargs["body"] = body

        return self._create_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def delete_cloud_integration_account(
        self,
        integration: str,
        account_id: str,
    ) -> None:
        """Delete a cloud integration account.

        Delete a cloud integration account.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :param account_id: Unique identifier of the cloud integration account.
        :type account_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        kwargs["account_id"] = account_id

        return self._delete_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_cloud_integration_account(
        self,
        integration: str,
        account_id: str,
    ) -> CloudIntegrationAccountResponse:
        """Get a cloud integration account.

        Get a cloud integration account.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :param account_id: Unique identifier of the cloud integration account.
        :type account_id: str
        :rtype: CloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        kwargs["account_id"] = account_id

        return self._get_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_cloud_integration_account_schema(
        self,
        integration: str,
    ) -> CloudIntegrationSchemaResponse:
        """Get a cloud integration account schema.

        Get the draft-07 JSON schema that drives validation and UI forms for an integration's account settings and secrets.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :rtype: CloudIntegrationSchemaResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        return self._get_cloud_integration_account_schema_endpoint.call_with_http_info(**kwargs)

    def list_cloud_integration_accounts(
        self,
        integration: str,
    ) -> CloudIntegrationAccountsResponse:
        """List cloud integration accounts.

        List all cloud integration accounts for an integration.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :rtype: CloudIntegrationAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        return self._list_cloud_integration_accounts_endpoint.call_with_http_info(**kwargs)

    def update_cloud_integration_account(
        self,
        integration: str,
        account_id: str,
        body: CloudIntegrationAccountUpdateRequest,
    ) -> CloudIntegrationAccountResponse:
        """Update a cloud integration account.

        Update a cloud integration account. Only the attributes provided are changed.

        :param integration: The integration slug the account belongs to, for example ``nebius-cloud``.
        :type integration: str
        :param account_id: Unique identifier of the cloud integration account.
        :type account_id: str
        :type body: CloudIntegrationAccountUpdateRequest
        :rtype: CloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["integration"] = integration

        kwargs["account_id"] = account_id

        kwargs["body"] = body

        return self._update_cloud_integration_account_endpoint.call_with_http_info(**kwargs)
