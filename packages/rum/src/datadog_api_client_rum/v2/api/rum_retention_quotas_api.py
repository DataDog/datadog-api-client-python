# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    UUID,
)
from datadog_api_client_rum.v2.model.rum_retention_quota_scope_type import RUMRetentionQuotaScopeType
from datadog_api_client_rum.v2.model.rum_retention_quota_config_response import RUMRetentionQuotaConfigResponse
from datadog_api_client_rum.v2.model.rum_retention_quota_config_update_request import (
    RUMRetentionQuotaConfigUpdateRequest,
)
from datadog_api_client_rum.version import __version__

_USER_AGENT = package_user_agent("rum", __version__)


class RUMRetentionQuotasApi:
    """
    Manage RUM retention quota configurations for your organization's RUM applications.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._delete_rum_quota_config_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/config/retention-quota/{scope_type}/{scope_id}",
                "operation_id": "delete_rum_quota_config",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "scope_type": {
                    "required": True,
                    "openapi_types": (RUMRetentionQuotaScopeType,),
                    "attribute": "scope_type",
                    "location": "path",
                },
                "scope_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "scope_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_rum_quota_config_endpoint = _Endpoint(
            settings={
                "response_type": (RUMRetentionQuotaConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/config/retention-quota/{scope_type}/{scope_id}",
                "operation_id": "get_rum_quota_config",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "scope_type": {
                    "required": True,
                    "openapi_types": (RUMRetentionQuotaScopeType,),
                    "attribute": "scope_type",
                    "location": "path",
                },
                "scope_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "scope_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._upsert_rum_quota_config_endpoint = _Endpoint(
            settings={
                "response_type": (RUMRetentionQuotaConfigResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/config/retention-quota/{scope_type}/{scope_id}",
                "operation_id": "upsert_rum_quota_config",
                "http_method": "PUT",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "scope_type": {
                    "required": True,
                    "openapi_types": (RUMRetentionQuotaScopeType,),
                    "attribute": "scope_type",
                    "location": "path",
                },
                "scope_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "scope_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RUMRetentionQuotaConfigUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def delete_rum_quota_config(
        self,
        scope_type: RUMRetentionQuotaScopeType,
        scope_id: UUID,
    ) -> None:
        """Delete a RUM retention quota configuration.

        Delete the RUM retention quota configuration for a given scope.

        :param scope_type: The type of scope the retention quota configuration applies to.
            ``application`` is the only supported scope type.
        :type scope_type: RUMRetentionQuotaScopeType
        :param scope_id: The identifier of the scope the retention quota configuration applies to.
            For the ``application`` scope, this is the RUM application ID.
        :type scope_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scope_type"] = scope_type

        kwargs["scope_id"] = scope_id

        return self._delete_rum_quota_config_endpoint.call_with_http_info(**kwargs)

    def get_rum_quota_config(
        self,
        scope_type: RUMRetentionQuotaScopeType,
        scope_id: UUID,
    ) -> RUMRetentionQuotaConfigResponse:
        """Get a RUM retention quota configuration.

        Get the RUM retention quota configuration for a given scope.

        :param scope_type: The type of scope the retention quota configuration applies to.
            ``application`` is the only supported scope type.
        :type scope_type: RUMRetentionQuotaScopeType
        :param scope_id: The identifier of the scope the retention quota configuration applies to.
            For the ``application`` scope, this is the RUM application ID.
        :type scope_id: UUID
        :rtype: RUMRetentionQuotaConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scope_type"] = scope_type

        kwargs["scope_id"] = scope_id

        return self._get_rum_quota_config_endpoint.call_with_http_info(**kwargs)

    def upsert_rum_quota_config(
        self,
        scope_type: RUMRetentionQuotaScopeType,
        scope_id: UUID,
        body: RUMRetentionQuotaConfigUpdateRequest,
    ) -> RUMRetentionQuotaConfigResponse:
        """Create or update a RUM retention quota config.

        Create or update the RUM retention quota configuration for a given scope.
        Returns the retention quota configuration object when the request is successful.

        :param scope_type: The type of scope the retention quota configuration applies to.
            ``application`` is the only supported scope type.
        :type scope_type: RUMRetentionQuotaScopeType
        :param scope_id: The identifier of the scope the retention quota configuration applies to.
            For the ``application`` scope, this is the RUM application ID.
        :type scope_id: UUID
        :param body: The definition of the RUM retention quota configuration to create or update.
        :type body: RUMRetentionQuotaConfigUpdateRequest
        :rtype: RUMRetentionQuotaConfigResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scope_type"] = scope_type

        kwargs["scope_id"] = scope_id

        kwargs["body"] = body

        return self._upsert_rum_quota_config_endpoint.call_with_http_info(**kwargs)
