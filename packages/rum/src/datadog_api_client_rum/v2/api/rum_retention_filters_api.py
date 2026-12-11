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
from datadog_api_client_rum.v2.model.rum_retention_filters_order_response import RumRetentionFiltersOrderResponse
from datadog_api_client_rum.v2.model.rum_retention_filters_order_request import RumRetentionFiltersOrderRequest
from datadog_api_client_rum.v2.model.rum_retention_filters_response import RumRetentionFiltersResponse
from datadog_api_client_rum.v2.model.rum_retention_filter_response import RumRetentionFilterResponse
from datadog_api_client_rum.v2.model.rum_retention_filter_create_request import RumRetentionFilterCreateRequest
from datadog_api_client_rum.v2.model.rum_exclusion_filters_response import RumExclusionFiltersResponse
from datadog_api_client_rum.v2.model.rum_exclusion_filter_response import RumExclusionFilterResponse
from datadog_api_client_rum.v2.model.rum_exclusion_filter_create_request import RumExclusionFilterCreateRequest
from datadog_api_client_rum.v2.model.rum_exclusion_filter_update_request import RumExclusionFilterUpdateRequest
from datadog_api_client_rum.v2.model.rum_permanent_retention_filters_response import (
    RumPermanentRetentionFiltersResponse,
)
from datadog_api_client_rum.v2.model.rum_permanent_retention_filter_response import RumPermanentRetentionFilterResponse
from datadog_api_client_rum.v2.model.rum_permanent_retention_filter_id import RumPermanentRetentionFilterID
from datadog_api_client_rum.v2.model.rum_permanent_retention_filter_update_request import (
    RumPermanentRetentionFilterUpdateRequest,
)
from datadog_api_client_rum.v2.model.rum_retention_filter_update_request import RumRetentionFilterUpdateRequest
from datadog_api_client_rum.version import __version__

_USER_AGENT = package_user_agent("rum", __version__)


class RumRetentionFiltersApi:
    """
    Manage retention filters through `Manage Applications <https://app.datadoghq.com/rum/list>`_ of RUM for your organization.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/exclusion",
                "operation_id": "create_exclusion_filter",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumExclusionFilterCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumRetentionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters",
                "operation_id": "create_retention_filter",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumRetentionFilterCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/exclusion/{ef_id}",
                "operation_id": "delete_exclusion_filter",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "ef_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ef_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/{rf_id}",
                "operation_id": "delete_retention_filter",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "rf_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rf_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/exclusion/{ef_id}",
                "operation_id": "get_exclusion_filter",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "ef_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ef_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_permanent_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumPermanentRetentionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/permanent/{permanent_rf_id}",
                "operation_id": "get_permanent_retention_filter",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "permanent_rf_id": {
                    "required": True,
                    "openapi_types": (RumPermanentRetentionFilterID,),
                    "attribute": "permanent_rf_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumRetentionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/{rf_id}",
                "operation_id": "get_retention_filter",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "rf_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rf_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_exclusion_filters_endpoint = _Endpoint(
            settings={
                "response_type": (RumExclusionFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/exclusion",
                "operation_id": "list_exclusion_filters",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_permanent_retention_filters_endpoint = _Endpoint(
            settings={
                "response_type": (RumPermanentRetentionFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/permanent",
                "operation_id": "list_permanent_retention_filters",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_retention_filters_endpoint = _Endpoint(
            settings={
                "response_type": (RumRetentionFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters",
                "operation_id": "list_retention_filters",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._order_retention_filters_endpoint = _Endpoint(
            settings={
                "response_type": (RumRetentionFiltersOrderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/relationships/retention_filters",
                "operation_id": "order_retention_filters",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumRetentionFiltersOrderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/exclusion/{ef_id}",
                "operation_id": "update_exclusion_filter",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "ef_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ef_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumExclusionFilterUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_permanent_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumPermanentRetentionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/permanent/{permanent_rf_id}",
                "operation_id": "update_permanent_retention_filter",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "permanent_rf_id": {
                    "required": True,
                    "openapi_types": (RumPermanentRetentionFilterID,),
                    "attribute": "permanent_rf_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumPermanentRetentionFilterUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_retention_filter_endpoint = _Endpoint(
            settings={
                "response_type": (RumRetentionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/rum/applications/{app_id}/retention_filters/{rf_id}",
                "operation_id": "update_retention_filter",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "app_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "app_id",
                    "location": "path",
                },
                "rf_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rf_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RumRetentionFilterUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_exclusion_filter(
        self,
        app_id: UUID,
        body: RumExclusionFilterCreateRequest,
    ) -> RumExclusionFilterResponse:
        """Create a RUM exclusion filter.

        Create an exclusion filter for a RUM application.
        Returns the created exclusion filter when the request is successful.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param body: The definition of the new RUM exclusion filter.
        :type body: RumExclusionFilterCreateRequest
        :rtype: RumExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["body"] = body

        return self._create_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def create_retention_filter(
        self,
        app_id: UUID,
        body: RumRetentionFilterCreateRequest,
    ) -> RumRetentionFilterResponse:
        """Create a RUM retention filter.

        Create a RUM retention filter for a RUM application.
        Returns RUM retention filter objects from the request body when the request is successful.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param body: The definition of the new RUM retention filter.
        :type body: RumRetentionFilterCreateRequest
        :rtype: RumRetentionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["body"] = body

        return self._create_retention_filter_endpoint.call_with_http_info(**kwargs)

    def delete_exclusion_filter(
        self,
        app_id: UUID,
        ef_id: str,
    ) -> None:
        """Delete a RUM exclusion filter.

        Delete an exclusion filter for a RUM application.
        The built-in Error Tracking exclusion filter ( ``error_tracking_exclusion_filter`` ) cannot be deleted;
        attempting to do so returns a ``405 Method Not Allowed`` response.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param ef_id: Exclusion filter ID.
        :type ef_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["ef_id"] = ef_id

        return self._delete_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def delete_retention_filter(
        self,
        app_id: UUID,
        rf_id: str,
    ) -> None:
        """Delete a RUM retention filter.

        Delete a RUM retention filter for a RUM application.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param rf_id: Retention filter ID.
        :type rf_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["rf_id"] = rf_id

        return self._delete_retention_filter_endpoint.call_with_http_info(**kwargs)

    def get_exclusion_filter(
        self,
        app_id: UUID,
        ef_id: str,
    ) -> RumExclusionFilterResponse:
        """Get a RUM exclusion filter.

        Get a single exclusion filter for a RUM application.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param ef_id: Exclusion filter ID.
        :type ef_id: str
        :rtype: RumExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["ef_id"] = ef_id

        return self._get_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def get_permanent_retention_filter(
        self,
        app_id: UUID,
        permanent_rf_id: RumPermanentRetentionFilterID,
    ) -> RumPermanentRetentionFilterResponse:
        """Get a permanent RUM retention filter.

        Get a permanent RUM retention filter for a RUM application by its identifier.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param permanent_rf_id: The identifier of the permanent RUM retention filter.
        :type permanent_rf_id: RumPermanentRetentionFilterID
        :rtype: RumPermanentRetentionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["permanent_rf_id"] = permanent_rf_id

        return self._get_permanent_retention_filter_endpoint.call_with_http_info(**kwargs)

    def get_retention_filter(
        self,
        app_id: UUID,
        rf_id: str,
    ) -> RumRetentionFilterResponse:
        """Get a RUM retention filter.

        Get a RUM retention filter for a RUM application.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param rf_id: Retention filter ID.
        :type rf_id: str
        :rtype: RumRetentionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["rf_id"] = rf_id

        return self._get_retention_filter_endpoint.call_with_http_info(**kwargs)

    def list_exclusion_filters(
        self,
        app_id: UUID,
    ) -> RumExclusionFiltersResponse:
        """Get all RUM exclusion filters.

        Get the list of exclusion filters for a RUM application.
        The built-in Error Tracking exclusion filter ( ``error_tracking_exclusion_filter`` ) is always returned first.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :rtype: RumExclusionFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        return self._list_exclusion_filters_endpoint.call_with_http_info(**kwargs)

    def list_permanent_retention_filters(
        self,
        app_id: UUID,
    ) -> RumPermanentRetentionFiltersResponse:
        """Get all permanent RUM retention filters.

        Get the list of permanent RUM retention filters for a RUM application.
        Permanent retention filters are predefined filters that cannot be created or deleted.
        For each filter, the ``editability`` block indicates which cross-product fields can be updated.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :rtype: RumPermanentRetentionFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        return self._list_permanent_retention_filters_endpoint.call_with_http_info(**kwargs)

    def list_retention_filters(
        self,
        app_id: UUID,
    ) -> RumRetentionFiltersResponse:
        """Get all RUM retention filters.

        Get the list of RUM retention filters for a RUM application.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :rtype: RumRetentionFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        return self._list_retention_filters_endpoint.call_with_http_info(**kwargs)

    def order_retention_filters(
        self,
        app_id: UUID,
        body: RumRetentionFiltersOrderRequest,
    ) -> RumRetentionFiltersOrderResponse:
        """Order RUM retention filters.

        Order RUM retention filters for a RUM application.
        Returns RUM retention filter objects without attributes from the request body when the request is successful.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param body: The list of RUM retention filter IDs along with their corresponding type to reorder.
        :type body: RumRetentionFiltersOrderRequest
        :rtype: RumRetentionFiltersOrderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["body"] = body

        return self._order_retention_filters_endpoint.call_with_http_info(**kwargs)

    def update_exclusion_filter(
        self,
        app_id: UUID,
        ef_id: str,
        body: RumExclusionFilterUpdateRequest,
    ) -> RumExclusionFilterResponse:
        """Update a RUM exclusion filter.

        Update an exclusion filter for a RUM application.
        For the built-in Error Tracking exclusion filter ( ``error_tracking_exclusion_filter`` ), only ``enabled`` can be
        updated; ``name`` , ``event_type`` , and ``query`` must be omitted.
        Returns the updated exclusion filter when the request is successful.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param ef_id: Exclusion filter ID.
        :type ef_id: str
        :param body: New definition of the RUM exclusion filter.
        :type body: RumExclusionFilterUpdateRequest
        :rtype: RumExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["ef_id"] = ef_id

        kwargs["body"] = body

        return self._update_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def update_permanent_retention_filter(
        self,
        app_id: UUID,
        permanent_rf_id: RumPermanentRetentionFilterID,
        body: RumPermanentRetentionFilterUpdateRequest,
    ) -> RumPermanentRetentionFilterResponse:
        """Update a permanent RUM retention filter.

        Update the cross-product sampling configuration of a permanent RUM retention filter for a RUM application.
        Only fields marked as editable in the ``editability`` block of the filter can be updated.
        Updating a non-editable field returns a ``400`` response.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param permanent_rf_id: The identifier of the permanent RUM retention filter.
        :type permanent_rf_id: RumPermanentRetentionFilterID
        :param body: New configuration of the permanent RUM retention filter.
        :type body: RumPermanentRetentionFilterUpdateRequest
        :rtype: RumPermanentRetentionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["permanent_rf_id"] = permanent_rf_id

        kwargs["body"] = body

        return self._update_permanent_retention_filter_endpoint.call_with_http_info(**kwargs)

    def update_retention_filter(
        self,
        app_id: UUID,
        rf_id: str,
        body: RumRetentionFilterUpdateRequest,
    ) -> RumRetentionFilterResponse:
        """Update a RUM retention filter.

        Update a RUM retention filter for a RUM application.
        Returns RUM retention filter objects from the request body when the request is successful.

        :param app_id: RUM application ID.
        :type app_id: UUID
        :param rf_id: Retention filter ID.
        :type rf_id: str
        :param body: New definition of the RUM retention filter.
        :type body: RumRetentionFilterUpdateRequest
        :rtype: RumRetentionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["app_id"] = app_id

        kwargs["rf_id"] = rf_id

        kwargs["body"] = body

        return self._update_retention_filter_endpoint.call_with_http_info(**kwargs)
