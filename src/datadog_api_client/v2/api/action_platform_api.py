# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.action_platform_connections_response import ActionPlatformConnectionsResponse
from datadog_api_client.v2.model.action_platform_connection import ActionPlatformConnection
from datadog_api_client.v2.model.action_platform_saved_actions_response import ActionPlatformSavedActionsResponse
from datadog_api_client.v2.model.action_platform_saved_action import ActionPlatformSavedAction
from datadog_api_client.v2.model.action_platform_saved_action_response import ActionPlatformSavedActionResponse
from datadog_api_client.v2.model.action_platform_create_saved_action_request import (
    ActionPlatformCreateSavedActionRequest,
)
from datadog_api_client.v2.model.action_platform_update_saved_action_request import (
    ActionPlatformUpdateSavedActionRequest,
)
from datadog_api_client.v2.model.action_platform_catalog_response import ActionPlatformCatalogResponse
from datadog_api_client.v2.model.action_platform_catalog_bundle_response import ActionPlatformCatalogBundleResponse


class ActionPlatformApi:
    """
    Manage action connections, saved actions, and catalogs.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_action_platform_saved_action_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformSavedActionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/saved_action",
                "operation_id": "create_action_platform_saved_action",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ActionPlatformCreateSavedActionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_action_platform_saved_action_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/saved_action/{saved_action_id}",
                "operation_id": "delete_action_platform_saved_action",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "saved_action_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "saved_action_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_action_platform_bundle_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformCatalogBundleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/workflow_actions/{bundle_name}",
                "operation_id": "get_action_platform_bundle",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "bundle_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "bundle_name",
                    "location": "path",
                },
                "client": {
                    "openapi_types": (str,),
                    "attribute": "client",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_action_connections_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformConnectionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/actions/connections",
                "operation_id": "list_action_connections",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_integration": {
                    "openapi_types": ([str],),
                    "attribute": "filter[integration]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": ([str],),
                    "attribute": "filter[tags]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_environment": {
                    "openapi_types": (str,),
                    "attribute": "filter[environment]",
                    "location": "query",
                },
                "filter_connection_ids": {
                    "openapi_types": ([str],),
                    "attribute": "filter[connection_ids]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_creator_ids": {
                    "openapi_types": ([str],),
                    "attribute": "filter[creator_ids]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "sort": {
                    "openapi_types": ([str],),
                    "attribute": "sort",
                    "location": "query",
                    "collection_format": "multi",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_action_platform_bundles_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformCatalogResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/workflow_actions",
                "operation_id": "list_action_platform_bundles",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "client": {
                    "openapi_types": (str,),
                    "attribute": "client",
                    "location": "query",
                },
                "filter_integrations": {
                    "openapi_types": (str,),
                    "attribute": "filter[integrations]",
                    "location": "query",
                },
                "filter_environments": {
                    "openapi_types": (str,),
                    "attribute": "filter[environments]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_action_platform_saved_actions_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformSavedActionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/saved_action",
                "operation_id": "list_action_platform_saved_actions",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_search_text_like": {
                    "openapi_types": (str,),
                    "attribute": "filter[search_text_like]",
                    "location": "query",
                },
                "client": {
                    "openapi_types": (str,),
                    "attribute": "client",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_action_platform_saved_action_endpoint = _Endpoint(
            settings={
                "response_type": (ActionPlatformSavedActionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/saved_action/{saved_action_id}",
                "operation_id": "update_action_platform_saved_action",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "saved_action_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "saved_action_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ActionPlatformUpdateSavedActionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_action_platform_saved_action(
        self,
        body: ActionPlatformCreateSavedActionRequest,
    ) -> ActionPlatformSavedActionResponse:
        """Create a saved action.

        Create a saved action. This API requires a registered application key with Actions API access
        enabled.

        :param body: Request document.
        :type body: ActionPlatformCreateSavedActionRequest
        :rtype: ActionPlatformSavedActionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_action_platform_saved_action_endpoint.call_with_http_info(**kwargs)

    def delete_action_platform_saved_action(
        self,
        saved_action_id: str,
    ) -> None:
        """Delete a saved action.

        Delete a saved action. This API requires a registered application key with Actions API access
        enabled.

        :param saved_action_id: Resource identifier.
        :type saved_action_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["saved_action_id"] = saved_action_id

        return self._delete_action_platform_saved_action_endpoint.call_with_http_info(**kwargs)

    def get_action_platform_bundle(
        self,
        bundle_name: str,
        *,
        client: Union[str, UnsetType] = unset,
    ) -> ActionPlatformCatalogBundleResponse:
        """Get an action bundle manifest.

        Get an action bundle manifest. This API requires a registered application key with Actions API
        access enabled. OAuth bearer tokens are not supported by this endpoint.

        :param bundle_name: Resource identifier.
        :type bundle_name: str
        :param client: Legacy client selector. The API accepts this unwrapped query parameter.
        :type client: str, optional
        :rtype: ActionPlatformCatalogBundleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["bundle_name"] = bundle_name

        if client is not unset:
            kwargs["client"] = client

        return self._get_action_platform_bundle_endpoint.call_with_http_info(**kwargs)

    def list_action_connections(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_integration: Union[List[str], UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_tags: Union[List[str], UnsetType] = unset,
        filter_environment: Union[str, UnsetType] = unset,
        filter_connection_ids: Union[List[str], UnsetType] = unset,
        filter_creator_ids: Union[List[str], UnsetType] = unset,
        sort: Union[List[str], UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> ActionPlatformConnectionsResponse:
        """List action connections.

        List action connections. This API requires a registered application key with Actions API access
        enabled.

        :param page_size: Number of resources per page. Defaults to 50.
        :type page_size: int, optional
        :param page_number: Zero-based page number. Defaults to 0.
        :type page_number: int, optional
        :param filter_integration: Integration types to include, such as AWS, HTTP, or RemoteAction.
        :type filter_integration: [str], optional
        :param filter_search: Comma-separated search terms to match against connections.
        :type filter_search: str, optional
        :param filter_tags: Connection tags to filter by.
        :type filter_tags: [str], optional
        :param filter_environment: Connection environment to filter by.
        :type filter_environment: str, optional
        :param filter_connection_ids: Connection identifiers to include.
        :type filter_connection_ids: [str], optional
        :param filter_creator_ids: Creator identifiers to include.
        :type filter_creator_ids: [str], optional
        :param sort: Sort fields, such as connection_name or created_at. Prefix a field with ``-`` for descending order.
        :type sort: [str], optional
        :param include: Related resources to include in the response.
        :type include: str, optional
        :rtype: ActionPlatformConnectionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_integration is not unset:
            kwargs["filter_integration"] = filter_integration

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_environment is not unset:
            kwargs["filter_environment"] = filter_environment

        if filter_connection_ids is not unset:
            kwargs["filter_connection_ids"] = filter_connection_ids

        if filter_creator_ids is not unset:
            kwargs["filter_creator_ids"] = filter_creator_ids

        if sort is not unset:
            kwargs["sort"] = sort

        if include is not unset:
            kwargs["include"] = include

        return self._list_action_connections_endpoint.call_with_http_info(**kwargs)

    def list_action_connections_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_integration: Union[List[str], UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_tags: Union[List[str], UnsetType] = unset,
        filter_environment: Union[str, UnsetType] = unset,
        filter_connection_ids: Union[List[str], UnsetType] = unset,
        filter_creator_ids: Union[List[str], UnsetType] = unset,
        sort: Union[List[str], UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[ActionPlatformConnection]:
        """List action connections.

        Provide a paginated version of :meth:`list_action_connections`, returning all items.

        :param page_size: Number of resources per page. Defaults to 50.
        :type page_size: int, optional
        :param page_number: Zero-based page number. Defaults to 0.
        :type page_number: int, optional
        :param filter_integration: Integration types to include, such as AWS, HTTP, or RemoteAction.
        :type filter_integration: [str], optional
        :param filter_search: Comma-separated search terms to match against connections.
        :type filter_search: str, optional
        :param filter_tags: Connection tags to filter by.
        :type filter_tags: [str], optional
        :param filter_environment: Connection environment to filter by.
        :type filter_environment: str, optional
        :param filter_connection_ids: Connection identifiers to include.
        :type filter_connection_ids: [str], optional
        :param filter_creator_ids: Creator identifiers to include.
        :type filter_creator_ids: [str], optional
        :param sort: Sort fields, such as connection_name or created_at. Prefix a field with ``-`` for descending order.
        :type sort: [str], optional
        :param include: Related resources to include in the response.
        :type include: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[ActionPlatformConnection]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_integration is not unset:
            kwargs["filter_integration"] = filter_integration

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_environment is not unset:
            kwargs["filter_environment"] = filter_environment

        if filter_connection_ids is not unset:
            kwargs["filter_connection_ids"] = filter_connection_ids

        if filter_creator_ids is not unset:
            kwargs["filter_creator_ids"] = filter_creator_ids

        if sort is not unset:
            kwargs["sort"] = sort

        if include is not unset:
            kwargs["include"] = include

        local_page_size = get_attribute_from_path(kwargs, "page_size", None)
        endpoint = self._list_action_connections_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_action_platform_bundles(
        self,
        *,
        client: Union[str, UnsetType] = unset,
        filter_integrations: Union[str, UnsetType] = unset,
        filter_environments: Union[str, UnsetType] = unset,
    ) -> ActionPlatformCatalogResponse:
        """List action bundles.

        List action bundles. This API requires a registered application key with Actions API access
        enabled. OAuth bearer tokens are not supported by this endpoint.

        :param client: Legacy client selector. The API accepts this unwrapped query parameter.
        :type client: str, optional
        :param filter_integrations: Comma-separated integration enum names to include, such as INTEGRATION_AWS.
        :type filter_integrations: str, optional
        :param filter_environments: Comma-separated action environments to include, such as aws or azure.
        :type filter_environments: str, optional
        :rtype: ActionPlatformCatalogResponse
        """
        kwargs: Dict[str, Any] = {}
        if client is not unset:
            kwargs["client"] = client

        if filter_integrations is not unset:
            kwargs["filter_integrations"] = filter_integrations

        if filter_environments is not unset:
            kwargs["filter_environments"] = filter_environments

        return self._list_action_platform_bundles_endpoint.call_with_http_info(**kwargs)

    def list_action_platform_saved_actions(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_search_text_like: Union[str, UnsetType] = unset,
        client: Union[str, UnsetType] = unset,
    ) -> ActionPlatformSavedActionsResponse:
        """List saved actions.

        List saved actions. This API requires a registered application key with Actions API access enabled.

        :param page_size: Number of resources per page. Defaults to 50.
        :type page_size: int, optional
        :param page_number: Zero-based page number. Defaults to 0.
        :type page_number: int, optional
        :param filter_search_text_like: Text to match against saved actions.
        :type filter_search_text_like: str, optional
        :param client: Legacy client selector. The API accepts this unwrapped query parameter.
        :type client: str, optional
        :rtype: ActionPlatformSavedActionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_search_text_like is not unset:
            kwargs["filter_search_text_like"] = filter_search_text_like

        if client is not unset:
            kwargs["client"] = client

        return self._list_action_platform_saved_actions_endpoint.call_with_http_info(**kwargs)

    def list_action_platform_saved_actions_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_search_text_like: Union[str, UnsetType] = unset,
        client: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[ActionPlatformSavedAction]:
        """List saved actions.

        Provide a paginated version of :meth:`list_action_platform_saved_actions`, returning all items.

        :param page_size: Number of resources per page. Defaults to 50.
        :type page_size: int, optional
        :param page_number: Zero-based page number. Defaults to 0.
        :type page_number: int, optional
        :param filter_search_text_like: Text to match against saved actions.
        :type filter_search_text_like: str, optional
        :param client: Legacy client selector. The API accepts this unwrapped query parameter.
        :type client: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[ActionPlatformSavedAction]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_search_text_like is not unset:
            kwargs["filter_search_text_like"] = filter_search_text_like

        if client is not unset:
            kwargs["client"] = client

        local_page_size = get_attribute_from_path(kwargs, "page_size", None)
        endpoint = self._list_action_platform_saved_actions_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_action_platform_saved_action(
        self,
        saved_action_id: str,
        body: ActionPlatformUpdateSavedActionRequest,
    ) -> ActionPlatformSavedActionResponse:
        """Update a saved action.

        Update a saved action. This API requires a registered application key with Actions API access
        enabled.

        :param saved_action_id: Resource identifier.
        :type saved_action_id: str
        :param body: Request document.
        :type body: ActionPlatformUpdateSavedActionRequest
        :rtype: ActionPlatformSavedActionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["saved_action_id"] = saved_action_id

        kwargs["body"] = body

        return self._update_action_platform_saved_action_endpoint.call_with_http_info(**kwargs)
