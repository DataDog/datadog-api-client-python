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
from datadog_api_client_incident_response.v2.model.create_page_response import CreatePageResponse
from datadog_api_client_incident_response.v2.model.create_page_request import CreatePageRequest
from datadog_api_client_incident_response.v2.model.reroute_on_call_page_request import RerouteOnCallPageRequest
from datadog_api_client_incident_response.version import __version__

_USER_AGENT = package_user_agent("incident-response", __version__)


class OnCallPagingApi:
    """
    Trigger and manage `Datadog On-Call <https://docs.datadoghq.com/service_management/on-call/>`_
    pages directly through the Datadog API.

    **Note** : On-Call Paging endpoints use a dedicated On-Call host for each Datadog site, not your organization's custom subdomain or the ``api.`` domain. Send all On-Call Paging requests, including requests to create a page, to the On-Call host for your site, such as ``navy.oncall.datadoghq.com`` for US1. The endpoint URLs on this page show the host for the site you select.

    The host only determines which Datadog site receives the request. Your access token determines which organization the request applies to.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._acknowledge_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}/acknowledge",
                "operation_id": "acknowledge_on_call_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
                "servers": [
                    {
                        "url": "https://{site}",
                        "variables": {
                            "site": {
                                "description": "The globally available endpoint for On-Call.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                        },
                    },
                    {
                        "url": "{protocol}://{name}",
                        "variables": {
                            "name": {
                                "description": "The full DNS name of the On-Call paging endpoint.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                            "protocol": {
                                "description": "The protocol for accessing the API.",
                                "default_value": "https",
                            },
                        },
                    },
                    {
                        "url": "https://{subdomain}.{site}",
                        "variables": {
                            "site": {
                                "description": "The Datadog site where the On-Call paging endpoint is deployed.",
                                "default_value": "datadoghq.com",
                                "enum_values": [
                                    "datadoghq.com",
                                    "datadoghq.eu",
                                ],
                            },
                            "subdomain": {
                                "description": "The On-Call paging subdomain.",
                                "default_value": "navy.oncall",
                                "enum_values": [
                                    "lava.oncall",
                                    "saffron.oncall",
                                    "navy.oncall",
                                    "coral.oncall",
                                    "teal.oncall",
                                    "beige.oncall",
                                    "scarlet.oncall",
                                ],
                            },
                        },
                    },
                ],
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._create_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": (CreatePageResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages",
                "operation_id": "create_on_call_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
                "servers": [
                    {
                        "url": "https://{site}",
                        "variables": {
                            "site": {
                                "description": "The globally available endpoint for On-Call.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                        },
                    },
                    {
                        "url": "{protocol}://{name}",
                        "variables": {
                            "name": {
                                "description": "The full DNS name of the On-Call paging endpoint.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                            "protocol": {
                                "description": "The protocol for accessing the API.",
                                "default_value": "https",
                            },
                        },
                    },
                    {
                        "url": "https://{subdomain}.{site}",
                        "variables": {
                            "site": {
                                "description": "The Datadog site where the On-Call paging endpoint is deployed.",
                                "default_value": "datadoghq.com",
                                "enum_values": [
                                    "datadoghq.com",
                                    "datadoghq.eu",
                                ],
                            },
                            "subdomain": {
                                "description": "The On-Call paging subdomain.",
                                "default_value": "navy.oncall",
                                "enum_values": [
                                    "lava.oncall",
                                    "saffron.oncall",
                                    "navy.oncall",
                                    "coral.oncall",
                                    "teal.oncall",
                                    "beige.oncall",
                                    "scarlet.oncall",
                                ],
                            },
                        },
                    },
                ],
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreatePageRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._escalate_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}/escalate",
                "operation_id": "escalate_on_call_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
                "servers": [
                    {
                        "url": "https://{site}",
                        "variables": {
                            "site": {
                                "description": "The globally available endpoint for On-Call.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                        },
                    },
                    {
                        "url": "{protocol}://{name}",
                        "variables": {
                            "name": {
                                "description": "The full DNS name of the On-Call paging endpoint.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                            "protocol": {
                                "description": "The protocol for accessing the API.",
                                "default_value": "https",
                            },
                        },
                    },
                    {
                        "url": "https://{subdomain}.{site}",
                        "variables": {
                            "site": {
                                "description": "The Datadog site where the On-Call paging endpoint is deployed.",
                                "default_value": "datadoghq.com",
                                "enum_values": [
                                    "datadoghq.com",
                                    "datadoghq.eu",
                                ],
                            },
                            "subdomain": {
                                "description": "The On-Call paging subdomain.",
                                "default_value": "navy.oncall",
                                "enum_values": [
                                    "lava.oncall",
                                    "saffron.oncall",
                                    "navy.oncall",
                                    "coral.oncall",
                                    "teal.oncall",
                                    "beige.oncall",
                                    "scarlet.oncall",
                                ],
                            },
                        },
                    },
                ],
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._reroute_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}/reroute",
                "operation_id": "reroute_on_call_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
                "servers": [
                    {
                        "url": "https://{site}",
                        "variables": {
                            "site": {
                                "description": "The globally available endpoint for On-Call.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                        },
                    },
                    {
                        "url": "{protocol}://{name}",
                        "variables": {
                            "name": {
                                "description": "The full DNS name of the On-Call paging endpoint.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                            "protocol": {
                                "description": "The protocol for accessing the API.",
                                "default_value": "https",
                            },
                        },
                    },
                    {
                        "url": "https://{subdomain}.{site}",
                        "variables": {
                            "site": {
                                "description": "The Datadog site where the On-Call paging endpoint is deployed.",
                                "default_value": "datadoghq.com",
                                "enum_values": [
                                    "datadoghq.com",
                                    "datadoghq.eu",
                                ],
                            },
                            "subdomain": {
                                "description": "The On-Call paging subdomain.",
                                "default_value": "navy.oncall",
                                "enum_values": [
                                    "lava.oncall",
                                    "saffron.oncall",
                                    "navy.oncall",
                                    "coral.oncall",
                                    "teal.oncall",
                                    "beige.oncall",
                                    "scarlet.oncall",
                                ],
                            },
                        },
                    },
                ],
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RerouteOnCallPageRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._resolve_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}/resolve",
                "operation_id": "resolve_on_call_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
                "servers": [
                    {
                        "url": "https://{site}",
                        "variables": {
                            "site": {
                                "description": "The globally available endpoint for On-Call.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                        },
                    },
                    {
                        "url": "{protocol}://{name}",
                        "variables": {
                            "name": {
                                "description": "The full DNS name of the On-Call paging endpoint.",
                                "default_value": "navy.oncall.datadoghq.com",
                                "enum_values": [
                                    "lava.oncall.datadoghq.com",
                                    "saffron.oncall.datadoghq.com",
                                    "navy.oncall.datadoghq.com",
                                    "coral.oncall.datadoghq.com",
                                    "teal.oncall.datadoghq.com",
                                    "beige.oncall.datadoghq.eu",
                                    "scarlet.oncall.datadoghq.com",
                                ],
                            },
                            "protocol": {
                                "description": "The protocol for accessing the API.",
                                "default_value": "https",
                            },
                        },
                    },
                    {
                        "url": "https://{subdomain}.{site}",
                        "variables": {
                            "site": {
                                "description": "The Datadog site where the On-Call paging endpoint is deployed.",
                                "default_value": "datadoghq.com",
                                "enum_values": [
                                    "datadoghq.com",
                                    "datadoghq.eu",
                                ],
                            },
                            "subdomain": {
                                "description": "The On-Call paging subdomain.",
                                "default_value": "navy.oncall",
                                "enum_values": [
                                    "lava.oncall",
                                    "saffron.oncall",
                                    "navy.oncall",
                                    "coral.oncall",
                                    "teal.oncall",
                                    "beige.oncall",
                                    "scarlet.oncall",
                                ],
                            },
                        },
                    },
                ],
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

    def acknowledge_on_call_page(
        self,
        page_id: UUID,
    ) -> None:
        """Acknowledge On-Call Page.

        Acknowledges an On-Call Page.

        :param page_id: The page ID.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._acknowledge_on_call_page_endpoint.call_with_http_info(**kwargs)

    def create_on_call_page(
        self,
        body: CreatePageRequest,
    ) -> CreatePageResponse:
        """Create On-Call Page.

        Trigger a new On-Call Page.

        :type body: CreatePageRequest
        :rtype: CreatePageResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_on_call_page_endpoint.call_with_http_info(**kwargs)

    def escalate_on_call_page(
        self,
        page_id: UUID,
    ) -> None:
        """Escalate On-Call Page.

        Escalates an On-Call Page.

        :param page_id: The page ID.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._escalate_on_call_page_endpoint.call_with_http_info(**kwargs)

    def reroute_on_call_page(
        self,
        page_id: UUID,
        body: RerouteOnCallPageRequest,
    ) -> None:
        """Reroute On-Call Page.

        Reroutes an On-Call Page.

        :param page_id: The page ID.
        :type page_id: UUID
        :type body: RerouteOnCallPageRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["body"] = body

        return self._reroute_on_call_page_endpoint.call_with_http_info(**kwargs)

    def resolve_on_call_page(
        self,
        page_id: UUID,
    ) -> None:
        """Resolve On-Call Page.

        Resolves an On-Call Page.

        :param page_id: The page ID.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._resolve_on_call_page_endpoint.call_with_http_info(**kwargs)
