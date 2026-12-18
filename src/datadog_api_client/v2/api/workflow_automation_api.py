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
from datadog_api_client.v2.model.list_workflows_response import ListWorkflowsResponse
from datadog_api_client.v2.model.workflow_list_item import WorkflowListItem
from datadog_api_client.v2.model.create_workflow_response import CreateWorkflowResponse
from datadog_api_client.v2.model.create_workflow_request import CreateWorkflowRequest
from datadog_api_client.v2.model.get_workflow_response import GetWorkflowResponse
from datadog_api_client.v2.model.update_workflow_response import UpdateWorkflowResponse
from datadog_api_client.v2.model.update_workflow_request import UpdateWorkflowRequest
from datadog_api_client.v2.model.workflow_list_instances_response import WorkflowListInstancesResponse
from datadog_api_client.v2.model.workflow_instance_create_response import WorkflowInstanceCreateResponse
from datadog_api_client.v2.model.workflow_instance_create_request import WorkflowInstanceCreateRequest
from datadog_api_client.v2.model.worklflow_get_instance_response import WorklflowGetInstanceResponse
from datadog_api_client.v2.model.worklflow_cancel_instance_response import WorklflowCancelInstanceResponse


class WorkflowAutomationApi:
    """
    Datadog Workflow Automation allows you to automate your end-to-end processes by connecting Datadog with the rest of your tech stack. Build workflows to auto-remediate your alerts, streamline your incident and security processes, and reduce manual toil. Workflow Automation supports over 1,000+ OOTB actions, including AWS, JIRA, ServiceNow, GitHub, and OpenAI. Learn more in our Workflow Automation docs `here <https://docs.datadoghq.com/service_management/workflows/>`_.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._cancel_workflow_instance_endpoint = _Endpoint(
            settings={
                "response_type": (WorklflowCancelInstanceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}/instances/{instance_id}/cancel",
                "operation_id": "cancel_workflow_instance",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
                "instance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "instance_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._create_workflow_endpoint = _Endpoint(
            settings={
                "response_type": (CreateWorkflowResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows",
                "operation_id": "create_workflow",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateWorkflowRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_workflow_instance_endpoint = _Endpoint(
            settings={
                "response_type": (WorkflowInstanceCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}/instances",
                "operation_id": "create_workflow_instance",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (WorkflowInstanceCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_workflow_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}",
                "operation_id": "delete_workflow",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_workflow_endpoint = _Endpoint(
            settings={
                "response_type": (GetWorkflowResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}",
                "operation_id": "get_workflow",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_workflow_instance_endpoint = _Endpoint(
            settings={
                "response_type": (WorklflowGetInstanceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}/instances/{instance_id}",
                "operation_id": "get_workflow_instance",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
                "instance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "instance_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_workflow_instances_endpoint = _Endpoint(
            settings={
                "response_type": (WorkflowListInstancesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}/instances",
                "operation_id": "list_workflow_instances",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_workflows_endpoint = _Endpoint(
            settings={
                "response_type": (ListWorkflowsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows",
                "operation_id": "list_workflows",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "limit": {
                    "openapi_types": (int,),
                    "attribute": "limit",
                    "location": "query",
                },
                "page": {
                    "openapi_types": (int,),
                    "attribute": "page",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_trigger_ids": {
                    "openapi_types": ([str],),
                    "attribute": "filter[triggerIds]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_include_unpublished": {
                    "openapi_types": (bool,),
                    "attribute": "filter[includeUnpublished]",
                    "location": "query",
                },
                "filter_include_specs": {
                    "openapi_types": (bool,),
                    "attribute": "filter[includeSpecs]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_workflow_endpoint = _Endpoint(
            settings={
                "response_type": (UpdateWorkflowResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/workflows/{workflow_id}",
                "operation_id": "update_workflow",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "workflow_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateWorkflowRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def cancel_workflow_instance(
        self,
        workflow_id: str,
        instance_id: str,
    ) -> WorklflowCancelInstanceResponse:
        """Cancel a workflow instance.

        Cancels a specific execution of a given workflow. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :param instance_id: The ID of the workflow instance.
        :type instance_id: str
        :rtype: WorklflowCancelInstanceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        kwargs["instance_id"] = instance_id

        return self._cancel_workflow_instance_endpoint.call_with_http_info(**kwargs)

    def create_workflow(
        self,
        body: CreateWorkflowRequest,
    ) -> CreateWorkflowResponse:
        """Create a Workflow.

        Create a new workflow, returning the workflow ID. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :type body: CreateWorkflowRequest
        :rtype: CreateWorkflowResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_workflow_endpoint.call_with_http_info(**kwargs)

    def create_workflow_instance(
        self,
        workflow_id: str,
        body: WorkflowInstanceCreateRequest,
    ) -> WorkflowInstanceCreateResponse:
        """Execute a workflow.

        Execute the given workflow. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        The request body must be a JSON object. If the body includes a ``meta.payload`` object, Datadog maps its fields to the workflow's input parameters. Datadog does not map other fields, but the workflow can access the raw request body as a string through ``Source.api.requestBody``. Requests with a body that is not valid JSON are rejected with a ``400`` error. For examples, see `Pass data in the API request body <https://docs.datadoghq.com/actions/workflows/trigger/#pass-data-in-the-api-request-body>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :type body: WorkflowInstanceCreateRequest
        :rtype: WorkflowInstanceCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        kwargs["body"] = body

        return self._create_workflow_instance_endpoint.call_with_http_info(**kwargs)

    def delete_workflow(
        self,
        workflow_id: str,
    ) -> None:
        """Delete an existing Workflow.

        Delete a workflow by ID. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        return self._delete_workflow_endpoint.call_with_http_info(**kwargs)

    def get_workflow(
        self,
        workflow_id: str,
    ) -> GetWorkflowResponse:
        """Get an existing Workflow.

        Get a workflow by ID. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :rtype: GetWorkflowResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        return self._get_workflow_endpoint.call_with_http_info(**kwargs)

    def get_workflow_instance(
        self,
        workflow_id: str,
        instance_id: str,
    ) -> WorklflowGetInstanceResponse:
        """Get a workflow instance.

        Get a specific execution of a given workflow. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :param instance_id: The ID of the workflow instance.
        :type instance_id: str
        :rtype: WorklflowGetInstanceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        kwargs["instance_id"] = instance_id

        return self._get_workflow_instance_endpoint.call_with_http_info(**kwargs)

    def list_workflow_instances(
        self,
        workflow_id: str,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> WorkflowListInstancesResponse:
        """List workflow instances.

        List all instances of a given workflow. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: WorkflowListInstancesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_workflow_instances_endpoint.call_with_http_info(**kwargs)

    def list_workflows(
        self,
        *,
        limit: Union[int, UnsetType] = unset,
        page: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_trigger_ids: Union[List[str], UnsetType] = unset,
        filter_include_unpublished: Union[bool, UnsetType] = unset,
        filter_include_specs: Union[bool, UnsetType] = unset,
    ) -> ListWorkflowsResponse:
        """List workflows.

        List all workflows in your organization. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param limit: The maximum number of workflows to return per page.
        :type limit: int, optional
        :param page: The page number to return, starting from 0.
        :type page: int, optional
        :param sort: The sort order for the returned workflows. Provide a comma-separated list of fields, each optionally prefixed with ``-`` for descending order. Supported fields are ``name`` , ``createdAt`` , ``updatedAt`` , ``creatorName`` , ``ownerName`` , and ``lastExecutedAt``.
        :type sort: str, optional
        :param filter_query: A search query used to filter the returned workflows. The query performs a case-insensitive substring match against each workflow's name, creator name, and handle. If the query contains a colon (for example, ``team:infra`` ), the query is treated as a ``key:value`` tag filter. To filter by owner, status, or other fields, or to combine conditions, use ``filter[search]`` instead.
        :type filter_query: str, optional
        :param filter_search: A search expression used to filter the returned workflows, using the same syntax as the Workflow Automation search bar. A term without a field, such as ``deploy`` , matches the workflow name, creator, owner, or handle (same as ``text:deploy`` ). To filter on a field, name it, for example ``owner:jane@example.com`` , ``name:deploy*`` , ``status:published`` , ``trigger:monitor`` , ``tag:env:prod`` , ``team:infra`` , or ``createdAt:>2025-01-01``. Adjacent terms are combined with ``AND``. Combine terms with ``AND`` , ``OR`` , ``NOT`` (or ``-`` ), and parentheses. ``*`` and ``?`` wildcards are supported for text fields. Supported fields are ``id`` , ``name`` , ``text`` , ``owner`` , ``trigger`` , ``status`` , ``handle`` , ``createdAt`` , ``updatedAt`` , ``lastExecutedAt`` , ``hasDraft`` , ``tag`` , ``team`` , and ``service``. Unlike the other filters, workflows of every status are returned unless the expression filters on ``status``. Cannot be combined with ``filter[query]`` , ``filter[triggerIds]`` , or ``filter[includeUnpublished]``. An invalid expression returns a 400 error.
        :type filter_search: str, optional
        :param filter_trigger_ids: Filters the returned workflows by one or more trigger types, such as ``monitor`` , ``schedule`` , or ``githubWebhook``. To specify the multiple types, repeat this parameter.
        :type filter_trigger_ids: [str], optional
        :param filter_include_unpublished: Whether to include unpublished workflows in the response.
        :type filter_include_unpublished: bool, optional
        :param filter_include_specs: Whether to include the full spec of each workflow in the response. When ``false`` (the default), each workflow's ``spec`` is returned as ``null``.
        :type filter_include_specs: bool, optional
        :rtype: ListWorkflowsResponse
        """
        kwargs: Dict[str, Any] = {}
        if limit is not unset:
            kwargs["limit"] = limit

        if page is not unset:
            kwargs["page"] = page

        if sort is not unset:
            kwargs["sort"] = sort

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_trigger_ids is not unset:
            kwargs["filter_trigger_ids"] = filter_trigger_ids

        if filter_include_unpublished is not unset:
            kwargs["filter_include_unpublished"] = filter_include_unpublished

        if filter_include_specs is not unset:
            kwargs["filter_include_specs"] = filter_include_specs

        return self._list_workflows_endpoint.call_with_http_info(**kwargs)

    def list_workflows_with_pagination(
        self,
        *,
        limit: Union[int, UnsetType] = unset,
        page: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_trigger_ids: Union[List[str], UnsetType] = unset,
        filter_include_unpublished: Union[bool, UnsetType] = unset,
        filter_include_specs: Union[bool, UnsetType] = unset,
    ) -> collections.abc.Iterable[WorkflowListItem]:
        """List workflows.

        Provide a paginated version of :meth:`list_workflows`, returning all items.

        :param limit: The maximum number of workflows to return per page.
        :type limit: int, optional
        :param page: The page number to return, starting from 0.
        :type page: int, optional
        :param sort: The sort order for the returned workflows. Provide a comma-separated list of fields, each optionally prefixed with ``-`` for descending order. Supported fields are ``name`` , ``createdAt`` , ``updatedAt`` , ``creatorName`` , ``ownerName`` , and ``lastExecutedAt``.
        :type sort: str, optional
        :param filter_query: A search query used to filter the returned workflows. The query performs a case-insensitive substring match against each workflow's name, creator name, and handle. If the query contains a colon (for example, ``team:infra`` ), the query is treated as a ``key:value`` tag filter. To filter by owner, status, or other fields, or to combine conditions, use ``filter[search]`` instead.
        :type filter_query: str, optional
        :param filter_search: A search expression used to filter the returned workflows, using the same syntax as the Workflow Automation search bar. A term without a field, such as ``deploy`` , matches the workflow name, creator, owner, or handle (same as ``text:deploy`` ). To filter on a field, name it, for example ``owner:jane@example.com`` , ``name:deploy*`` , ``status:published`` , ``trigger:monitor`` , ``tag:env:prod`` , ``team:infra`` , or ``createdAt:>2025-01-01``. Adjacent terms are combined with ``AND``. Combine terms with ``AND`` , ``OR`` , ``NOT`` (or ``-`` ), and parentheses. ``*`` and ``?`` wildcards are supported for text fields. Supported fields are ``id`` , ``name`` , ``text`` , ``owner`` , ``trigger`` , ``status`` , ``handle`` , ``createdAt`` , ``updatedAt`` , ``lastExecutedAt`` , ``hasDraft`` , ``tag`` , ``team`` , and ``service``. Unlike the other filters, workflows of every status are returned unless the expression filters on ``status``. Cannot be combined with ``filter[query]`` , ``filter[triggerIds]`` , or ``filter[includeUnpublished]``. An invalid expression returns a 400 error.
        :type filter_search: str, optional
        :param filter_trigger_ids: Filters the returned workflows by one or more trigger types, such as ``monitor`` , ``schedule`` , or ``githubWebhook``. To specify the multiple types, repeat this parameter.
        :type filter_trigger_ids: [str], optional
        :param filter_include_unpublished: Whether to include unpublished workflows in the response.
        :type filter_include_unpublished: bool, optional
        :param filter_include_specs: Whether to include the full spec of each workflow in the response. When ``false`` (the default), each workflow's ``spec`` is returned as ``null``.
        :type filter_include_specs: bool, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[WorkflowListItem]
        """
        kwargs: Dict[str, Any] = {}
        if limit is not unset:
            kwargs["limit"] = limit

        if page is not unset:
            kwargs["page"] = page

        if sort is not unset:
            kwargs["sort"] = sort

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_trigger_ids is not unset:
            kwargs["filter_trigger_ids"] = filter_trigger_ids

        if filter_include_unpublished is not unset:
            kwargs["filter_include_unpublished"] = filter_include_unpublished

        if filter_include_specs is not unset:
            kwargs["filter_include_specs"] = filter_include_specs

        local_page_size = get_attribute_from_path(kwargs, "limit", 50)
        endpoint = self._list_workflows_endpoint
        set_attribute_from_path(kwargs, "limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_workflow(
        self,
        workflow_id: str,
        body: UpdateWorkflowRequest,
    ) -> UpdateWorkflowResponse:
        """Update an existing Workflow.

        Update a workflow by ID. This API requires a `registered application key <https://docs.datadoghq.com/api/latest/action-connection/#register-a-new-app-key>`_. Alternatively, you can configure these permissions `in the UI <https://docs.datadoghq.com/account_management/api-app-keys/#actions-api-access>`_.

        :param workflow_id: The ID of the workflow.
        :type workflow_id: str
        :type body: UpdateWorkflowRequest
        :rtype: UpdateWorkflowResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["workflow_id"] = workflow_id

        kwargs["body"] = body

        return self._update_workflow_endpoint.call_with_http_info(**kwargs)
