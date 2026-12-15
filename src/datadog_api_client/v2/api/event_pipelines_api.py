# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.v2.model.event_pipeline_order_response import EventPipelineOrderResponse
from datadog_api_client.v2.model.event_pipeline_order_update_request import EventPipelineOrderUpdateRequest
from datadog_api_client.v2.model.event_pipelines_list_response import EventPipelinesListResponse
from datadog_api_client.v2.model.event_pipeline_response import EventPipelineResponse
from datadog_api_client.v2.model.event_pipeline_create_request import EventPipelineCreateRequest
from datadog_api_client.v2.model.event_pipeline_update_request import EventPipelineUpdateRequest


class EventPipelinesApi:
    """
    Event pipelines parse, enrich and normalize events after intake and before they are stored.
    Each pipeline applies an ordered list of processors to the events that match its filter, and
    pipelines run in the organization's pipeline order.

    Processors are managed inline as part of their pipeline: create, update, remove or reorder them
    by updating the pipeline.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_event_pipeline_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelineResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipelines",
                "operation_id": "create_event_pipeline",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (EventPipelineCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_event_pipeline_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipelines/{pipeline_id}",
                "operation_id": "delete_event_pipeline",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "pipeline_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "pipeline_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_event_pipeline_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelineResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipelines/{pipeline_id}",
                "operation_id": "get_event_pipeline",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "pipeline_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "pipeline_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_event_pipeline_order_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelineOrderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipeline_order",
                "operation_id": "get_event_pipeline_order",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_event_pipelines_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelinesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipelines",
                "operation_id": "list_event_pipelines",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_event_pipeline_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelineResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipelines/{pipeline_id}",
                "operation_id": "update_event_pipeline",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "pipeline_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "pipeline_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (EventPipelineUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_event_pipeline_order_endpoint = _Endpoint(
            settings={
                "response_type": (EventPipelineOrderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/events/config/pipeline_order",
                "operation_id": "update_event_pipeline_order",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (EventPipelineOrderUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_event_pipeline(
        self,
        body: EventPipelineCreateRequest,
    ) -> EventPipelineResponse:
        """Create an event pipeline.

        Create an event pipeline, with its processors, at the end of the pipeline order.
        The ``events_write_pipelines`` permission also grants writing the pipeline's processors.

        :param body: The definition of the new event pipeline.
        :type body: EventPipelineCreateRequest
        :rtype: EventPipelineResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_event_pipeline_endpoint.call_with_http_info(**kwargs)

    def delete_event_pipeline(
        self,
        pipeline_id: str,
    ) -> None:
        """Delete an event pipeline.

        Delete an event pipeline and its processors. Deleting a read-only integration pipeline returns 403.

        :param pipeline_id: The ID of the event pipeline.
        :type pipeline_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["pipeline_id"] = pipeline_id

        return self._delete_event_pipeline_endpoint.call_with_http_info(**kwargs)

    def get_event_pipeline(
        self,
        pipeline_id: str,
    ) -> EventPipelineResponse:
        """Get an event pipeline.

        Get an event pipeline of your organization, with its processors.

        :param pipeline_id: The ID of the event pipeline.
        :type pipeline_id: str
        :rtype: EventPipelineResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["pipeline_id"] = pipeline_id

        return self._get_event_pipeline_endpoint.call_with_http_info(**kwargs)

    def get_event_pipeline_order(
        self,
    ) -> EventPipelineOrderResponse:
        """Get the event pipeline order.

        Get the order in which event pipelines run, including read-only integration pipelines.

        :rtype: EventPipelineOrderResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_event_pipeline_order_endpoint.call_with_http_info(**kwargs)

    def list_event_pipelines(
        self,
    ) -> EventPipelinesListResponse:
        """List event pipelines.

        Get every event pipeline of your organization, in processing order.
        The list includes read-only integration pipelines.

        :rtype: EventPipelinesListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_event_pipelines_endpoint.call_with_http_info(**kwargs)

    def update_event_pipeline(
        self,
        pipeline_id: str,
        body: EventPipelineUpdateRequest,
    ) -> EventPipelineResponse:
        """Update an event pipeline.

        Replace an event pipeline, including its full ordered list of processors.
        Any omitted optional attribute is reset, and omitting ``processors`` removes every processor.
        The ``events_write_pipelines`` permission also grants writing the pipeline's processors.
        Updating a read-only integration pipeline returns 403.

        :param pipeline_id: The ID of the event pipeline.
        :type pipeline_id: str
        :param body: The new definition of the event pipeline.
        :type body: EventPipelineUpdateRequest
        :rtype: EventPipelineResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["pipeline_id"] = pipeline_id

        kwargs["body"] = body

        return self._update_event_pipeline_endpoint.call_with_http_info(**kwargs)

    def update_event_pipeline_order(
        self,
        body: EventPipelineOrderUpdateRequest,
    ) -> EventPipelineOrderResponse:
        """Update the event pipeline order.

        Set the order in which event pipelines run. The request must list the ID of every event pipeline
        in the organization, including read-only integration pipelines, each exactly once.

        :param body: The new event pipeline order.
        :type body: EventPipelineOrderUpdateRequest
        :rtype: EventPipelineOrderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_event_pipeline_order_endpoint.call_with_http_info(**kwargs)
