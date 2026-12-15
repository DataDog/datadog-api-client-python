# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_accounts_response import (
    OpenAIAuditLogsIntegrationAccountsResponse,
)
from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_response import (
    OpenAIAuditLogsIntegrationAccountResponse,
)
from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_create_request import (
    OpenAIAuditLogsIntegrationAccountCreateRequest,
)
from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_update_request import (
    OpenAIAuditLogsIntegrationAccountUpdateRequest,
)
from datadog_api_client_integrations.version import __version__

_USER_AGENT = package_user_agent("integrations", __version__)


class OpenAIAuditLogsIntegrationApi:
    """
    Manage your Datadog OpenAI Audit Logs integration accounts and account resources
    directly through the Datadog API. See the
    `OpenAI Audit Logs integration page <https://docs.datadoghq.com/integrations/openai-audit-logs/>`_ for
    more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_open_ai_audit_logs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (OpenAIAuditLogsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/openai-audit-logs/accounts",
                "operation_id": "create_open_ai_audit_logs_integration_account",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (OpenAIAuditLogsIntegrationAccountCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_open_ai_audit_logs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/openai-audit-logs/accounts/{account_id}",
                "operation_id": "delete_open_ai_audit_logs_integration_account",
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

        self._get_open_ai_audit_logs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (OpenAIAuditLogsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/openai-audit-logs/accounts/{account_id}",
                "operation_id": "get_open_ai_audit_logs_integration_account",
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

        self._list_open_ai_audit_logs_integration_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (OpenAIAuditLogsIntegrationAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/openai-audit-logs/accounts",
                "operation_id": "list_open_ai_audit_logs_integration_accounts",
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

        self._update_open_ai_audit_logs_integration_account_endpoint = _Endpoint(
            settings={
                "response_type": (OpenAIAuditLogsIntegrationAccountResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/integration-interfaces/openai-audit-logs/accounts/{account_id}",
                "operation_id": "update_open_ai_audit_logs_integration_account",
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
                    "openapi_types": (OpenAIAuditLogsIntegrationAccountUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_open_ai_audit_logs_integration_account(
        self,
        body: OpenAIAuditLogsIntegrationAccountCreateRequest,
    ) -> OpenAIAuditLogsIntegrationAccountResponse:
        """Create an OpenAI Audit Logs integration account.

        Create an OpenAI Audit Logs integration account.

        :type body: OpenAIAuditLogsIntegrationAccountCreateRequest
        :rtype: OpenAIAuditLogsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_open_ai_audit_logs_integration_account_endpoint.call_with_http_info(**kwargs)

    def delete_open_ai_audit_logs_integration_account(
        self,
        account_id: str,
    ) -> None:
        """Delete an OpenAI Audit Logs integration account.

        Delete an OpenAI Audit Logs integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._delete_open_ai_audit_logs_integration_account_endpoint.call_with_http_info(**kwargs)

    def get_open_ai_audit_logs_integration_account(
        self,
        account_id: str,
    ) -> OpenAIAuditLogsIntegrationAccountResponse:
        """Get an OpenAI Audit Logs integration account.

        Get an OpenAI Audit Logs integration account.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :rtype: OpenAIAuditLogsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        return self._get_open_ai_audit_logs_integration_account_endpoint.call_with_http_info(**kwargs)

    def list_open_ai_audit_logs_integration_accounts(
        self,
    ) -> OpenAIAuditLogsIntegrationAccountsResponse:
        """List OpenAI Audit Logs integration accounts.

        List OpenAI Audit Logs integration accounts.

        :rtype: OpenAIAuditLogsIntegrationAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_open_ai_audit_logs_integration_accounts_endpoint.call_with_http_info(**kwargs)

    def update_open_ai_audit_logs_integration_account(
        self,
        account_id: str,
        body: OpenAIAuditLogsIntegrationAccountUpdateRequest,
    ) -> OpenAIAuditLogsIntegrationAccountResponse:
        """Update an OpenAI Audit Logs integration account.

        Update an OpenAI Audit Logs integration account. Only the fields provided are changed.

        :param account_id: Unique identifier of the integration account.
        :type account_id: str
        :type body: OpenAIAuditLogsIntegrationAccountUpdateRequest
        :rtype: OpenAIAuditLogsIntegrationAccountResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["account_id"] = account_id

        kwargs["body"] = body

        return self._update_open_ai_audit_logs_integration_account_endpoint.call_with_http_info(**kwargs)
