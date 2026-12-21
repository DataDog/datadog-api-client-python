# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.folder_list_response import FolderListResponse
from datadog_api_client.v2.model.folder_response import FolderResponse
from datadog_api_client.v2.model.folder_create_request import FolderCreateRequest
from datadog_api_client.v2.model.folder_item_parent_response import FolderItemParentResponse
from datadog_api_client.v2.model.folder_item_parent_request import FolderItemParentRequest
from datadog_api_client.v2.model.folder_item_parent_add_request import FolderItemParentAddRequest
from datadog_api_client.v2.model.folder_detail_response import FolderDetailResponse
from datadog_api_client.v2.model.folder_include import FolderInclude
from datadog_api_client.v2.model.folder_update_request import FolderUpdateRequest
from datadog_api_client.v2.model.folder_items_response import FolderItemsResponse
from datadog_api_client.v2.model.folder_items_request import FolderItemsRequest


class NotebooksFoldersApi:
    """
    Create and manage notebook folders and organize notebooks and nested folders.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._add_folder_item_parent_endpoint = _Endpoint(
            settings={
                "response_type": (FolderItemParentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/items/{item}/relationships/parent",
                "operation_id": "add_folder_item_parent",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "item": {
                    "required": True,
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "item",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (FolderItemParentAddRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._add_folder_items_endpoint = _Endpoint(
            settings={
                "response_type": (FolderDetailResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}/relationships/items",
                "operation_id": "add_folder_items",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (FolderItemsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_folder_endpoint = _Endpoint(
            settings={
                "response_type": (FolderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders",
                "operation_id": "create_folder",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (FolderCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_folder_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}",
                "operation_id": "delete_folder",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_folder_endpoint = _Endpoint(
            settings={
                "response_type": (FolderDetailResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}",
                "operation_id": "get_folder",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (FolderInclude,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_folder_items_endpoint = _Endpoint(
            settings={
                "response_type": (FolderItemsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}/items",
                "operation_id": "list_folder_items",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_folders_endpoint = _Endpoint(
            settings={
                "response_type": (FolderListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders",
                "operation_id": "list_folders",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_favorited": {
                    "openapi_types": (bool,),
                    "attribute": "filter[favorited]",
                    "location": "query",
                },
                "filter_q": {
                    "validation": {
                        "max_length": 255,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[q]",
                    "location": "query",
                },
                "filter_author_id": {
                    "validation": {
                        "max_length": 4000,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[author_id]",
                    "location": "query",
                },
                "filter_team_id": {
                    "validation": {
                        "max_length": 4000,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[team_id]",
                    "location": "query",
                },
                "filter_root_only": {
                    "openapi_types": (bool,),
                    "attribute": "filter[root_only]",
                    "location": "query",
                },
                "filter_resource_id": {
                    "validation": {
                        "max_length": 20,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[resource_id]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 100,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "sort": {
                    "validation": {
                        "max_length": 255,
                    },
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._remove_folder_item_parent_endpoint = _Endpoint(
            settings={
                "response_type": (FolderItemParentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/items/{item}/relationships/parent",
                "operation_id": "remove_folder_item_parent",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "item": {
                    "required": True,
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "item",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._remove_folder_items_endpoint = _Endpoint(
            settings={
                "response_type": (FolderDetailResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}/relationships/items",
                "operation_id": "remove_folder_items",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (FolderItemsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_folder_endpoint = _Endpoint(
            settings={
                "response_type": (FolderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/{folder_id}",
                "operation_id": "update_folder",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "folder_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "folder_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (FolderUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_folder_item_parent_endpoint = _Endpoint(
            settings={
                "response_type": (FolderItemParentResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/folders/items/{item}/relationships/parent",
                "operation_id": "update_folder_item_parent",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "item": {
                    "required": True,
                    "validation": {},
                    "openapi_types": (str,),
                    "attribute": "item",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (FolderItemParentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def add_folder_item_parent(
        self,
        item: str,
        body: FolderItemParentAddRequest,
    ) -> FolderItemParentResponse:
        """Move an item into a notebook folder.

        Move one notebook or folder into a destination folder by adding its parent relationship. The item URL uses
        the item's existing ID, remains stable across moves, and has no source-folder precondition.

        :param item: The item type and ID. Use ``notebook:`` followed by a positive notebook ID, such as ``notebook:1234`` ,
            or ``folder:`` followed by a folder UUID. The API validates the folder UUID and returns ``400`` if it is invalid.
        :type item: str
        :type body: FolderItemParentAddRequest
        :rtype: FolderItemParentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["item"] = item

        kwargs["body"] = body

        return self._add_folder_item_parent_endpoint.call_with_http_info(**kwargs)

    def add_folder_items(
        self,
        folder_id: UUID,
        body: FolderItemsRequest,
    ) -> FolderDetailResponse:
        """Add items to a notebook folder.

        Add notebooks or nested folders to a notebook folder. Items already filed in another folder return ``409`` ,
        and the API validates hierarchy constraints before writing. Existing memberships remain unchanged, and an
        empty request is accepted as a no-op.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :type body: FolderItemsRequest
        :rtype: FolderDetailResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        kwargs["body"] = body

        return self._add_folder_items_endpoint.call_with_http_info(**kwargs)

    def create_folder(
        self,
        body: FolderCreateRequest,
    ) -> FolderResponse:
        """Create a notebook folder.

        Create a notebook folder, optionally adding existing notebooks and nesting existing folders.

        :type body: FolderCreateRequest
        :rtype: FolderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_folder_endpoint.call_with_http_info(**kwargs)

    def delete_folder(
        self,
        folder_id: UUID,
    ) -> None:
        """Delete a notebook folder.

        Delete an empty notebook folder. A non-empty folder returns ``409 folder_not_empty``.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        return self._delete_folder_endpoint.call_with_http_info(**kwargs)

    def get_folder(
        self,
        folder_id: UUID,
        *,
        include: Union[FolderInclude, UnsetType] = unset,
    ) -> FolderDetailResponse:
        """Get a notebook folder.

        Get notebook folder metadata and direct-content relationship linkage. Set ``include=items`` to include the
        visible direct contents as JSON:API included resources. Expanded folder trees are not supported.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :param include: Include the visible direct contents in the top-level ``included`` array.
        :type include: FolderInclude, optional
        :rtype: FolderDetailResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_folder_endpoint.call_with_http_info(**kwargs)

    def list_folder_items(
        self,
        folder_id: UUID,
    ) -> FolderItemsResponse:
        """List items in a notebook folder.

        List the visible notebooks and nested folders directly contained in a notebook folder. Expanded folder trees
        are not supported.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :rtype: FolderItemsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        return self._list_folder_items_endpoint.call_with_http_info(**kwargs)

    def list_folders(
        self,
        *,
        filter_favorited: Union[bool, UnsetType] = unset,
        filter_q: Union[str, UnsetType] = unset,
        filter_author_id: Union[str, UnsetType] = unset,
        filter_team_id: Union[str, UnsetType] = unset,
        filter_root_only: Union[bool, UnsetType] = unset,
        filter_resource_id: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
    ) -> FolderListResponse:
        """List notebook folders.

        List notebook folders visible in the current organization, with filtering, sorting, and pagination.
        Favorite metadata and filtering are read-only; this API does not include favorite mutations.

        :param filter_favorited: Return only notebook folders favorited by the requesting user when true.
        :type filter_favorited: bool, optional
        :param filter_q: Case-insensitive literal substring search on the notebook folder name.
        :type filter_q: str, optional
        :param filter_author_id: Comma-separated author UUIDs. A notebook folder matches any supplied author and must also match the team filter when both are set.
        :type filter_author_id: str, optional
        :param filter_team_id: Comma-separated list of up to 20 team UUIDs. A notebook folder matches if its author belongs to at least one
            of the specified teams. Using this filter requires both ``teams_read`` and ``notebooks_read`` permissions.
        :type filter_team_id: str, optional
        :param filter_root_only: Exclude notebook folders nested in another active folder when true.
        :type filter_root_only: bool, optional
        :param filter_resource_id: Return only notebook folders directly containing this visible notebook ID.
        :type filter_resource_id: str, optional
        :param page_number: Page number, starting at 1.
        :type page_number: int, optional
        :param page_size: Maximum notebook folders per page.
        :type page_size: int, optional
        :param sort: Comma-separated fields from name, modified_at, created_at, and is_favorited.
            Prefix a field with ``-`` for descending order.
        :type sort: str, optional
        :rtype: FolderListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_favorited is not unset:
            kwargs["filter_favorited"] = filter_favorited

        if filter_q is not unset:
            kwargs["filter_q"] = filter_q

        if filter_author_id is not unset:
            kwargs["filter_author_id"] = filter_author_id

        if filter_team_id is not unset:
            kwargs["filter_team_id"] = filter_team_id

        if filter_root_only is not unset:
            kwargs["filter_root_only"] = filter_root_only

        if filter_resource_id is not unset:
            kwargs["filter_resource_id"] = filter_resource_id

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_folders_endpoint.call_with_http_info(**kwargs)

    def remove_folder_item_parent(
        self,
        item: str,
    ) -> FolderItemParentResponse:
        """Detach an item from its parent folder.

        Detach one notebook or folder from its parent folder without deleting the item. The detached item becomes a
        top-level item. The API ignores an item that has no parent.

        :param item: The item type and ID. Use ``notebook:`` followed by a positive notebook ID, such as ``notebook:1234`` ,
            or ``folder:`` followed by a folder UUID. The API validates the folder UUID and returns ``400`` if it is invalid.
        :type item: str
        :rtype: FolderItemParentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["item"] = item

        return self._remove_folder_item_parent_endpoint.call_with_http_info(**kwargs)

    def remove_folder_items(
        self,
        folder_id: UUID,
        body: FolderItemsRequest,
    ) -> FolderDetailResponse:
        """Remove items from a notebook folder.

        Remove memberships from a notebook folder without deleting the underlying notebooks or nested folders.
        The API ignores IDs that are not direct members and accepts an empty request as a no-op.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :type body: FolderItemsRequest
        :rtype: FolderDetailResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        kwargs["body"] = body

        return self._remove_folder_items_endpoint.call_with_http_info(**kwargs)

    def update_folder(
        self,
        folder_id: UUID,
        body: FolderUpdateRequest,
    ) -> FolderResponse:
        """Update a notebook folder.

        Rename a notebook folder or update its description. Omit a property to leave it unchanged, or set
        ``description`` to null to clear the description.

        :param folder_id: The notebook folder UUID.
        :type folder_id: UUID
        :type body: FolderUpdateRequest
        :rtype: FolderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["folder_id"] = folder_id

        kwargs["body"] = body

        return self._update_folder_endpoint.call_with_http_info(**kwargs)

    def update_folder_item_parent(
        self,
        item: str,
        body: FolderItemParentRequest,
    ) -> FolderItemParentResponse:
        """Update an item's parent folder.

        Move or file one notebook or folder by updating its parent relationship. Set ``data`` to null to detach the
        item from its folder. The item URL is stable across moves and has no source-folder precondition.

        :param item: The item type and ID. Use ``notebook:`` followed by a positive notebook ID, such as ``notebook:1234`` ,
            or ``folder:`` followed by a folder UUID. The API validates the folder UUID and returns ``400`` if it is invalid.
        :type item: str
        :type body: FolderItemParentRequest
        :rtype: FolderItemParentResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["item"] = item

        kwargs["body"] = body

        return self._update_folder_item_parent_endpoint.call_with_http_info(**kwargs)
