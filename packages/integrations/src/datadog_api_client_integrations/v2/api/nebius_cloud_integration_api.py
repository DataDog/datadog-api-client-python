# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_integrations.v2.model.nebius_cloud_integration_accounts_response import (
    NebiusCloudIntegrationAccountsResponse,
)
from datadog_api_client_integrations.v2.model.nebius_cloud_integration_account_response import (
    NebiusCloudIntegrationAccountResponse,
)
from datadog_api_client_integrations.v2.model.nebius_cloud_integration_account_create_request import (
    NebiusCloudIntegrationAccountCreateRequest,
)
from datadog_api_client_integrations.v2.model.nebius_cloud_integration_account_update_request import (
    NebiusCloudIntegrationAccountUpdateRequest,
)
from datadog_api_client_integrations.version import __version__

_USER_AGENT = package_user_agent("integrations", __version__)


class NebiusCloudIntegrationApi:
    """
    Manage your Datadog Nebius Cloud integration accounts and account resources
    directly through the Datadog API. See the
    `Nebius Cloud integration page <https://docs.datadoghq.com/integrations/nebius_cloud/>`_ for
    more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_nebius_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (NebiusCloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/nebius-cloud/accounts",
                "operation_id": "create_nebius_cloud_integration_account",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (NebiusCloudIntegrationAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_nebius_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/nebius-cloud/accounts/{account_id}",
                "operation_id": "delete_nebius_cloud_integration_account",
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

        self._get_nebius_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (NebiusCloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/nebius-cloud/accounts/{account_id}",
                "operation_id": "get_nebius_cloud_integration_account",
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

        self._list_nebius_cloud_integration_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (NebiusCloudIntegrationAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/nebius-cloud/accounts",
                "operation_id": "list_nebius_cloud_integration_accounts",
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

        self._update_nebius_cloud_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (NebiusCloudIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/nebius-cloud/accounts/{account_id}",
                "operation_id": "update_nebius_cloud_integration_account",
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
                    "openapi_types": (NebiusCloudIntegrationAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_nebius_cloud_integration_account(
        self,
        body: NebiusCloudIntegrationAccountCreateRequest,
    ) -> NebiusCloudIntegrationAccountResponse:
        """Create a Nebius Cloud integration account.

        Create a Nebius Cloud integration account.

        :type body: NebiusCloudIntegrationAccountCreateRequest
        :rtype: NebiusCloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_nebius_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def delete_nebius_cloud_integration_account(
        self,
        account_id: str,
    ) -> None:
        """Delete a Nebius Cloud integration account.

        Delete a Nebius Cloud integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._delete_nebius_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_nebius_cloud_integration_account(
        self,
        account_id: str,
    ) -> NebiusCloudIntegrationAccountResponse:
        """Get a Nebius Cloud integration account.

        Get a Nebius Cloud integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: NebiusCloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._get_nebius_cloud_integration_account_endpoint.call_with_http_info(**kwargs)

    def list_nebius_cloud_integration_accounts(
        self,
    ) -> NebiusCloudIntegrationAccountsResponse:
        """List Nebius Cloud integration accounts.

        List Nebius Cloud integration accounts.

        :rtype: NebiusCloudIntegrationAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_nebius_cloud_integration_accounts_endpoint.call_with_http_info(**kwargs)

    def update_nebius_cloud_integration_account(
        self,
        account_id: str,
        body: NebiusCloudIntegrationAccountUpdateRequest,
    ) -> NebiusCloudIntegrationAccountResponse:
        """Update a Nebius Cloud integration account.

        Update a Nebius Cloud integration account. Only the fields provided are changed.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :type body: NebiusCloudIntegrationAccountUpdateRequest
        :rtype: NebiusCloudIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        kwargs["body"] = body

        return self._update_nebius_cloud_integration_account_endpoint.call_with_http_info(**kwargs)
