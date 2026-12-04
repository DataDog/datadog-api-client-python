# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_status_pages.v2.model.status_page_array import StatusPageArray
from datadog_api_client_status_pages.v2.model.status_page import StatusPage
from datadog_api_client_status_pages.v2.model.create_status_page_request import CreateStatusPageRequest
from datadog_api_client_status_pages.v2.model.degradation_array import DegradationArray
from datadog_api_client_status_pages.v2.model.maintenance_array import MaintenanceArray
from datadog_api_client_status_pages.v2.model.patch_status_page_request import PatchStatusPageRequest
from datadog_api_client_status_pages.v2.model.status_page_email_access_policy_array_response import (
    StatusPageEmailAccessPolicyArrayResponse,
)
from datadog_api_client_status_pages.v2.model.status_page_email_access_policy_response import (
    StatusPageEmailAccessPolicyResponse,
)
from datadog_api_client_status_pages.v2.model.create_status_page_email_access_policy_request import (
    CreateStatusPageEmailAccessPolicyRequest,
)
from datadog_api_client_status_pages.v2.model.status_pages_component_array import StatusPagesComponentArray
from datadog_api_client_status_pages.v2.model.status_pages_component import StatusPagesComponent
from datadog_api_client_status_pages.v2.model.create_component_request import CreateComponentRequest
from datadog_api_client_status_pages.v2.model.patch_component_request import PatchComponentRequest
from datadog_api_client_status_pages.v2.model.degradation_template_array import DegradationTemplateArray
from datadog_api_client_status_pages.v2.model.degradation_template import DegradationTemplate
from datadog_api_client_status_pages.v2.model.create_degradation_template_request import (
    CreateDegradationTemplateRequest,
)
from datadog_api_client_status_pages.v2.model.patch_degradation_template_request import PatchDegradationTemplateRequest
from datadog_api_client_status_pages.v2.model.degradation import Degradation
from datadog_api_client_status_pages.v2.model.create_degradation_request import CreateDegradationRequest
from datadog_api_client_status_pages.v2.model.create_backfilled_degradation_request import (
    CreateBackfilledDegradationRequest,
)
from datadog_api_client_status_pages.v2.model.patch_degradation_request import PatchDegradationRequest
from datadog_api_client_status_pages.v2.model.degradation_update import DegradationUpdate
from datadog_api_client_status_pages.v2.model.patch_degradation_update_request import PatchDegradationUpdateRequest
from datadog_api_client_status_pages.v2.model.maintenance_template_array import MaintenanceTemplateArray
from datadog_api_client_status_pages.v2.model.maintenance_template import MaintenanceTemplate
from datadog_api_client_status_pages.v2.model.create_maintenance_template_request import (
    CreateMaintenanceTemplateRequest,
)
from datadog_api_client_status_pages.v2.model.patch_maintenance_template_request import PatchMaintenanceTemplateRequest
from datadog_api_client_status_pages.v2.model.maintenance import Maintenance
from datadog_api_client_status_pages.v2.model.create_maintenance_request import CreateMaintenanceRequest
from datadog_api_client_status_pages.v2.model.create_backfilled_maintenance_request import (
    CreateBackfilledMaintenanceRequest,
)
from datadog_api_client_status_pages.v2.model.patch_maintenance_request import PatchMaintenanceRequest
from datadog_api_client_status_pages.v2.model.maintenance_update import MaintenanceUpdate
from datadog_api_client_status_pages.v2.model.patch_maintenance_update_request import PatchMaintenanceUpdateRequest
from datadog_api_client_status_pages.version import __version__

_USER_AGENT = package_user_agent("status-pages", __version__)


class StatusPagesApi:
    """
    Manage your status pages and communicate service disruptions to stakeholders via Datadog's API. See the `Status Pages documentation <https://docs.datadoghq.com/incident_response/status_pages/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_backfilled_degradation_endpoint = _Endpoint(
            settings={
                "response_type": (Degradation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/backfill",
                "operation_id": "create_backfilled_degradation",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateBackfilledDegradationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_backfilled_maintenance_endpoint = _Endpoint(
            settings={
                "response_type": (Maintenance,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenances/backfill",
                "operation_id": "create_backfilled_maintenance",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateBackfilledMaintenanceRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_component_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPagesComponent,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/components",
                "operation_id": "create_component",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateComponentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_degradation_endpoint = _Endpoint(
            settings={
                "response_type": (Degradation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations",
                "operation_id": "create_degradation",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "notify_subscribers": {
                    "openapi_types": (bool,),
                    "attribute": "notify_subscribers",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateDegradationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_degradation_template_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradation_templates",
                "operation_id": "create_degradation_template",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateDegradationTemplateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_email_access_policy_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPageEmailAccessPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/access_policies/email",
                "operation_id": "create_email_access_policy",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateStatusPageEmailAccessPolicyRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_maintenance_endpoint = _Endpoint(
            settings={
                "response_type": (Maintenance,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenances",
                "operation_id": "create_maintenance",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "notify_subscribers": {
                    "openapi_types": (bool,),
                    "attribute": "notify_subscribers",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateMaintenanceRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_maintenance_template_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenance_templates",
                "operation_id": "create_maintenance_template",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateMaintenanceTemplateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_status_page_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPage,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages",
                "operation_id": "create_status_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateStatusPageRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_component_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/components/{component_id}",
                "operation_id": "delete_component",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "component_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "component_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_degradation_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/{degradation_id}",
                "operation_id": "delete_degradation",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "degradation_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "degradation_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_degradation_template_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradation_templates/{template_id}",
                "operation_id": "delete_degradation_template",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_email_access_policy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/access_policies/email/{policy_id}",
                "operation_id": "delete_email_access_policy",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "policy_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "policy_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_maintenance_template_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenance_templates/{template_id}",
                "operation_id": "delete_maintenance_template",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_status_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}",
                "operation_id": "delete_status_page",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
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

        self._edit_degradation_update_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationUpdate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/{degradation_id}/updates/{update_id}",
                "operation_id": "edit_degradation_update",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "degradation_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "degradation_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "update_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "update_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchDegradationUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_component_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPagesComponent,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/components/{component_id}",
                "operation_id": "get_component",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "component_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "component_id",
                    "location": "path",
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

        self._get_degradation_endpoint = _Endpoint(
            settings={
                "response_type": (Degradation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/{degradation_id}",
                "operation_id": "get_degradation",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "degradation_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "degradation_id",
                    "location": "path",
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

        self._get_degradation_template_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradation_templates/{template_id}",
                "operation_id": "get_degradation_template",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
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

        self._get_maintenance_endpoint = _Endpoint(
            settings={
                "response_type": (Maintenance,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenances/{maintenance_id}",
                "operation_id": "get_maintenance",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "maintenance_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "maintenance_id",
                    "location": "path",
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

        self._get_maintenance_template_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenance_templates/{template_id}",
                "operation_id": "get_maintenance_template",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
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

        self._get_status_page_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPage,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}",
                "operation_id": "get_status_page",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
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

        self._list_components_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPagesComponentArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/components",
                "operation_id": "list_components",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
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

        self._list_degradations_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/degradations",
                "operation_id": "list_degradations",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_page_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[page_id]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "filter_source_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[source_id]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_degradation_templates_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationTemplateArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradation_templates",
                "operation_id": "list_degradation_templates",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_email_access_policies_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPageEmailAccessPolicyArrayResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/access_policies/email",
                "operation_id": "list_email_access_policies",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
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

        self._list_maintenances_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/maintenances",
                "operation_id": "list_maintenances",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_page_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[page_id]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "sort": {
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

        self._list_maintenance_templates_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceTemplateArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenance_templates",
                "operation_id": "list_maintenance_templates",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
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

        self._list_status_pages_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPageArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages",
                "operation_id": "list_status_pages",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_domain_prefix": {
                    "openapi_types": (str,),
                    "attribute": "filter[domain_prefix]",
                    "location": "query",
                },
                "filter_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[name]",
                    "location": "query",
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

        self._patch_maintenance_update_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceUpdate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenances/{maintenance_id}/updates/{update_id}",
                "operation_id": "patch_maintenance_update",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "maintenance_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "maintenance_id",
                    "location": "path",
                },
                "update_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "update_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchMaintenanceUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._publish_status_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/publish",
                "operation_id": "publish_status_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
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

        self._soft_delete_degradation_update_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/{degradation_id}/updates/{update_id}",
                "operation_id": "soft_delete_degradation_update",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "degradation_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "degradation_id",
                    "location": "path",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "update_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "update_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._unpublish_status_page_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/unpublish",
                "operation_id": "unpublish_status_page",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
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

        self._update_component_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPagesComponent,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/components/{component_id}",
                "operation_id": "update_component",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "component_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "component_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchComponentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_degradation_endpoint = _Endpoint(
            settings={
                "response_type": (Degradation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradations/{degradation_id}",
                "operation_id": "update_degradation",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "notify_subscribers": {
                    "openapi_types": (bool,),
                    "attribute": "notify_subscribers",
                    "location": "query",
                },
                "degradation_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "degradation_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchDegradationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_degradation_template_endpoint = _Endpoint(
            settings={
                "response_type": (DegradationTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/degradation_templates/{template_id}",
                "operation_id": "update_degradation_template",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchDegradationTemplateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_maintenance_endpoint = _Endpoint(
            settings={
                "response_type": (Maintenance,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenances/{maintenance_id}",
                "operation_id": "update_maintenance",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "notify_subscribers": {
                    "openapi_types": (bool,),
                    "attribute": "notify_subscribers",
                    "location": "query",
                },
                "maintenance_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "maintenance_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchMaintenanceRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_maintenance_template_endpoint = _Endpoint(
            settings={
                "response_type": (MaintenanceTemplate,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}/maintenance_templates/{template_id}",
                "operation_id": "update_maintenance_template",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "template_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "template_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchMaintenanceTemplateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_status_page_endpoint = _Endpoint(
            settings={
                "response_type": (StatusPage,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/statuspages/{page_id}",
                "operation_id": "update_status_page",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "delete_subscribers": {
                    "openapi_types": (bool,),
                    "attribute": "delete_subscribers",
                    "location": "query",
                },
                "page_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (PatchStatusPageRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_backfilled_degradation(
        self,
        page_id: UUID,
        body: CreateBackfilledDegradationRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Degradation:
        """Create backfilled degradation.

        Creates a backfilled degradation with predefined updates.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateBackfilledDegradationRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Degradation
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["page_id"] = page_id

        kwargs["body"] = body

        return self._create_backfilled_degradation_endpoint.call_with_http_info(**kwargs)

    def create_backfilled_maintenance(
        self,
        page_id: UUID,
        body: CreateBackfilledMaintenanceRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Maintenance:
        """Create backfilled maintenance.

        Creates a backfilled maintenance with predefined updates.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateBackfilledMaintenanceRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Maintenance
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["page_id"] = page_id

        kwargs["body"] = body

        return self._create_backfilled_maintenance_endpoint.call_with_http_info(**kwargs)

    def create_component(
        self,
        page_id: UUID,
        body: CreateComponentRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPagesComponent:
        """Create component.

        Creates a new component.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateComponentRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page, group.
        :type include: str, optional
        :rtype: StatusPagesComponent
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_component_endpoint.call_with_http_info(**kwargs)

    def create_degradation(
        self,
        page_id: UUID,
        body: CreateDegradationRequest,
        *,
        notify_subscribers: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> Degradation:
        """Create degradation.

        Creates a new degradation.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateDegradationRequest
        :param notify_subscribers: Whether to notify page subscribers of the degradation.
        :type notify_subscribers: bool, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Degradation
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if notify_subscribers is not unset:
            kwargs["notify_subscribers"] = notify_subscribers

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_degradation_endpoint.call_with_http_info(**kwargs)

    def create_degradation_template(
        self,
        page_id: UUID,
        body: CreateDegradationTemplateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> DegradationTemplate:
        """Create degradation template.

        Creates a new degradation template.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateDegradationTemplateRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: DegradationTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_degradation_template_endpoint.call_with_http_info(**kwargs)

    def create_email_access_policy(
        self,
        page_id: UUID,
        body: CreateStatusPageEmailAccessPolicyRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPageEmailAccessPolicyResponse:
        """Create an email access policy.

        Creates an email access policy for a private status page.

        :param page_id: The ID of the private status page.
        :type page_id: UUID
        :type body: CreateStatusPageEmailAccessPolicyRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, status_page.
        :type include: str, optional
        :rtype: StatusPageEmailAccessPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_email_access_policy_endpoint.call_with_http_info(**kwargs)

    def create_maintenance(
        self,
        page_id: UUID,
        body: CreateMaintenanceRequest,
        *,
        notify_subscribers: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> Maintenance:
        """Schedule maintenance.

        Schedules a new maintenance.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateMaintenanceRequest
        :param notify_subscribers: Whether to notify page subscribers of the maintenance.
        :type notify_subscribers: bool, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Maintenance
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if notify_subscribers is not unset:
            kwargs["notify_subscribers"] = notify_subscribers

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_maintenance_endpoint.call_with_http_info(**kwargs)

    def create_maintenance_template(
        self,
        page_id: UUID,
        body: CreateMaintenanceTemplateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> MaintenanceTemplate:
        """Create maintenance template.

        Creates a new maintenance template.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: CreateMaintenanceTemplateRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: MaintenanceTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_maintenance_template_endpoint.call_with_http_info(**kwargs)

    def create_status_page(
        self,
        body: CreateStatusPageRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPage:
        """Create status page.

        Creates a new status page in an unpublished state. Use the dedicated `publish <#publish-status-page>`_ status page endpoint to publish the page after creation.

        :type body: CreateStatusPageRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user.
        :type include: str, optional
        :rtype: StatusPage
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_status_page_endpoint.call_with_http_info(**kwargs)

    def delete_component(
        self,
        page_id: UUID,
        component_id: UUID,
    ) -> None:
        """Delete component.

        Deletes a component by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param component_id: The ID of the component.
        :type component_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["component_id"] = component_id

        return self._delete_component_endpoint.call_with_http_info(**kwargs)

    def delete_degradation(
        self,
        page_id: UUID,
        degradation_id: UUID,
    ) -> None:
        """Delete degradation.

        Deletes a degradation by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param degradation_id: The ID of the degradation.
        :type degradation_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["degradation_id"] = degradation_id

        return self._delete_degradation_endpoint.call_with_http_info(**kwargs)

    def delete_degradation_template(
        self,
        page_id: UUID,
        template_id: UUID,
    ) -> None:
        """Delete degradation template.

        Deletes a degradation template by its ID (soft delete).

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["template_id"] = template_id

        return self._delete_degradation_template_endpoint.call_with_http_info(**kwargs)

    def delete_email_access_policy(
        self,
        page_id: UUID,
        policy_id: UUID,
    ) -> None:
        """Delete an email access policy.

        Deletes an email access policy from a private status page.

        :param page_id: The ID of the private status page.
        :type page_id: UUID
        :param policy_id: The ID of the email access policy.
        :type policy_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["policy_id"] = policy_id

        return self._delete_email_access_policy_endpoint.call_with_http_info(**kwargs)

    def delete_maintenance_template(
        self,
        page_id: UUID,
        template_id: UUID,
    ) -> None:
        """Delete maintenance template.

        Deletes a maintenance template by its ID (soft delete).

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["template_id"] = template_id

        return self._delete_maintenance_template_endpoint.call_with_http_info(**kwargs)

    def delete_status_page(
        self,
        page_id: UUID,
    ) -> None:
        """Delete status page.

        Deletes a status page by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._delete_status_page_endpoint.call_with_http_info(**kwargs)

    def edit_degradation_update(
        self,
        degradation_id: UUID,
        page_id: UUID,
        update_id: UUID,
        body: PatchDegradationUpdateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> DegradationUpdate:
        """Edit degradation update.

        Edits a specific degradation update.

        :param degradation_id: The ID of the degradation.
        :type degradation_id: UUID
        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param update_id: The ID of the degradation update.
        :type update_id: UUID
        :type body: PatchDegradationUpdateRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, degradation, status_page.
        :type include: str, optional
        :rtype: DegradationUpdate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["degradation_id"] = degradation_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["page_id"] = page_id

        kwargs["update_id"] = update_id

        kwargs["body"] = body

        return self._edit_degradation_update_endpoint.call_with_http_info(**kwargs)

    def get_component(
        self,
        page_id: UUID,
        component_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPagesComponent:
        """Get component.

        Retrieves a specific component by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param component_id: The ID of the component.
        :type component_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page, group.
        :type include: str, optional
        :rtype: StatusPagesComponent
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["component_id"] = component_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_component_endpoint.call_with_http_info(**kwargs)

    def get_degradation(
        self,
        page_id: UUID,
        degradation_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Degradation:
        """Get degradation.

        Retrieves a specific degradation by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param degradation_id: The ID of the degradation.
        :type degradation_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Degradation
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["degradation_id"] = degradation_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_degradation_endpoint.call_with_http_info(**kwargs)

    def get_degradation_template(
        self,
        page_id: UUID,
        template_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> DegradationTemplate:
        """Get degradation template.

        Retrieves a specific degradation template by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: DegradationTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["template_id"] = template_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_degradation_template_endpoint.call_with_http_info(**kwargs)

    def get_maintenance(
        self,
        page_id: UUID,
        maintenance_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Maintenance:
        """Get maintenance.

        Retrieves a specific maintenance by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param maintenance_id: The ID of the maintenance.
        :type maintenance_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Maintenance
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["maintenance_id"] = maintenance_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_maintenance_endpoint.call_with_http_info(**kwargs)

    def get_maintenance_template(
        self,
        page_id: UUID,
        template_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> MaintenanceTemplate:
        """Get maintenance template.

        Retrieves a specific maintenance template by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: MaintenanceTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["template_id"] = template_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_maintenance_template_endpoint.call_with_http_info(**kwargs)

    def get_status_page(
        self,
        page_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPage:
        """Get status page.

        Retrieves a specific status page by its ID.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user.
        :type include: str, optional
        :rtype: StatusPage
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_status_page_endpoint.call_with_http_info(**kwargs)

    def list_components(
        self,
        page_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPagesComponentArray:
        """List components.

        Lists all components for a status page.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page, group.
        :type include: str, optional
        :rtype: StatusPagesComponentArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        return self._list_components_endpoint.call_with_http_info(**kwargs)

    def list_degradations(
        self,
        *,
        filter_page_id: Union[str, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        filter_status: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        filter_source_id: Union[str, UnsetType] = unset,
    ) -> DegradationArray:
        """List degradations.

        Lists all degradations for the organization. Optionally filter by status and page.

        :param filter_page_id: Optional page id filter.
        :type filter_page_id: str, optional
        :param page_offset: Offset to use as the start of the page.
        :type page_offset: int, optional
        :param page_limit: The number of degradations to return per page.
        :type page_limit: int, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :param filter_status: Optional degradation status filter. Supported values: investigating, identified, monitoring, resolved.
        :type filter_status: str, optional
        :param sort: Sort order. Prefix with '-' for descending. Supported values: created_at, -created_at, modified_at, -modified_at.
        :type sort: str, optional
        :param filter_source_id: Optional source ID filter. Returns only degradations whose source matches this ID (for example, an incident ID).
        :type filter_source_id: str, optional
        :rtype: DegradationArray
        """
        kwargs: Dict[str, Any] = {}
        if filter_page_id is not unset:
            kwargs["filter_page_id"] = filter_page_id

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if include is not unset:
            kwargs["include"] = include

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if sort is not unset:
            kwargs["sort"] = sort

        if filter_source_id is not unset:
            kwargs["filter_source_id"] = filter_source_id

        return self._list_degradations_endpoint.call_with_http_info(**kwargs)

    def list_degradation_templates(
        self,
        page_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> DegradationTemplateArray:
        """List degradation templates.

        Lists all degradation templates for a status page.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: DegradationTemplateArray
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["page_id"] = page_id

        return self._list_degradation_templates_endpoint.call_with_http_info(**kwargs)

    def list_email_access_policies(
        self,
        page_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPageEmailAccessPolicyArrayResponse:
        """List email access policies.

        Lists the email access policies for a private status page.

        :param page_id: The ID of the private status page.
        :type page_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, status_page.
        :type include: str, optional
        :rtype: StatusPageEmailAccessPolicyArrayResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        return self._list_email_access_policies_endpoint.call_with_http_info(**kwargs)

    def list_maintenances(
        self,
        *,
        filter_page_id: Union[str, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        filter_status: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
    ) -> MaintenanceArray:
        """List maintenances.

        Lists all maintenances for the organization. Optionally filter by status and page.

        :param filter_page_id: Optional page id filter.
        :type filter_page_id: str, optional
        :param page_offset: Offset to use as the start of the page.
        :type page_offset: int, optional
        :param page_limit: The number of maintenances to return per page.
        :type page_limit: int, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :param filter_status: Optional maintenance status filter. Supported values: scheduled, in_progress, completed.
        :type filter_status: str, optional
        :param sort: Sort order. Prefix with '-' for descending. Supported values: created_at, -created_at, start_date, -start_date.
        :type sort: str, optional
        :rtype: MaintenanceArray
        """
        kwargs: Dict[str, Any] = {}
        if filter_page_id is not unset:
            kwargs["filter_page_id"] = filter_page_id

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if include is not unset:
            kwargs["include"] = include

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_maintenances_endpoint.call_with_http_info(**kwargs)

    def list_maintenance_templates(
        self,
        page_id: UUID,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> MaintenanceTemplateArray:
        """List maintenance templates.

        Lists all maintenance templates for a status page.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: MaintenanceTemplateArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        return self._list_maintenance_templates_endpoint.call_with_http_info(**kwargs)

    def list_status_pages(
        self,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_domain_prefix: Union[str, UnsetType] = unset,
        filter_name: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPageArray:
        """List status pages.

        Lists all status pages for the organization.

        :param page_offset: Offset to use as the start of the page.
        :type page_offset: int, optional
        :param page_limit: The number of status pages to return per page.
        :type page_limit: int, optional
        :param filter_domain_prefix: Filter status pages by exact domain prefix match. Returns at most one result.
        :type filter_domain_prefix: str, optional
        :param filter_name: Filter status pages by name with case-insensitive substring matching.
        :type filter_name: str, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user.
        :type include: str, optional
        :rtype: StatusPageArray
        """
        kwargs: Dict[str, Any] = {}
        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_domain_prefix is not unset:
            kwargs["filter_domain_prefix"] = filter_domain_prefix

        if filter_name is not unset:
            kwargs["filter_name"] = filter_name

        if include is not unset:
            kwargs["include"] = include

        return self._list_status_pages_endpoint.call_with_http_info(**kwargs)

    def patch_maintenance_update(
        self,
        page_id: UUID,
        maintenance_id: UUID,
        update_id: UUID,
        body: PatchMaintenanceUpdateRequest,
    ) -> MaintenanceUpdate:
        """Edit maintenance update.

        Edits the message of a specific maintenance update. Editing is allowed regardless of the parent maintenance's status, including completed and canceled maintenances.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param maintenance_id: The ID of the maintenance.
        :type maintenance_id: UUID
        :param update_id: The ID of the maintenance update.
        :type update_id: UUID
        :type body: PatchMaintenanceUpdateRequest
        :rtype: MaintenanceUpdate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["maintenance_id"] = maintenance_id

        kwargs["update_id"] = update_id

        kwargs["body"] = body

        return self._patch_maintenance_update_endpoint.call_with_http_info(**kwargs)

    def publish_status_page(
        self,
        page_id: UUID,
    ) -> None:
        """Publish status page.

        Publishes a status page. For pages of type ``public`` , makes the status page available on the public internet and requires the ``status_pages_public_page_publish`` permission. For pages of type ``internal`` , makes the status page available under the ``status-pages/$domain_prefix/view`` route within the Datadog organization and requires the ``status_pages_internal_page_publish`` permission. For pages of type ``private`` , makes the status page available to users authorized by its email access policies and requires the ``status_pages_private_page_publish`` permission. A private status page must have at least one email access policy before it can be published.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._publish_status_page_endpoint.call_with_http_info(**kwargs)

    def soft_delete_degradation_update(
        self,
        degradation_id: UUID,
        page_id: UUID,
        update_id: UUID,
    ) -> None:
        """Soft delete degradation update.

        Soft-deletes a degradation update.

        :param degradation_id: The ID of the degradation.
        :type degradation_id: UUID
        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param update_id: The ID of the degradation update.
        :type update_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["degradation_id"] = degradation_id

        kwargs["page_id"] = page_id

        kwargs["update_id"] = update_id

        return self._soft_delete_degradation_update_endpoint.call_with_http_info(**kwargs)

    def unpublish_status_page(
        self,
        page_id: UUID,
    ) -> None:
        """Unpublish status page.

        Unpublishes a status page. For pages of type ``public`` , removes the status page from the public internet and requires the ``status_pages_public_page_publish`` permission. For pages of type ``internal`` , removes the ``status-pages/$domain_prefix/view`` route from the Datadog organization and requires the ``status_pages_internal_page_publish`` permission. For pages of type ``private`` , removes access to the private status page and requires the ``status_pages_private_page_publish`` permission.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._unpublish_status_page_endpoint.call_with_http_info(**kwargs)

    def update_component(
        self,
        page_id: UUID,
        component_id: UUID,
        body: PatchComponentRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPagesComponent:
        """Update component.

        Updates an existing component's attributes.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param component_id: The ID of the component.
        :type component_id: UUID
        :type body: PatchComponentRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page, group.
        :type include: str, optional
        :rtype: StatusPagesComponent
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["component_id"] = component_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_component_endpoint.call_with_http_info(**kwargs)

    def update_degradation(
        self,
        page_id: UUID,
        degradation_id: UUID,
        body: PatchDegradationRequest,
        *,
        notify_subscribers: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> Degradation:
        """Update degradation.

        Updates an existing degradation's attributes.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param degradation_id: The ID of the degradation.
        :type degradation_id: UUID
        :type body: PatchDegradationRequest
        :param notify_subscribers: Whether to notify page subscribers of the degradation.
        :type notify_subscribers: bool, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Degradation
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if notify_subscribers is not unset:
            kwargs["notify_subscribers"] = notify_subscribers

        kwargs["degradation_id"] = degradation_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_degradation_endpoint.call_with_http_info(**kwargs)

    def update_degradation_template(
        self,
        template_id: UUID,
        page_id: UUID,
        body: PatchDegradationTemplateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> DegradationTemplate:
        """Update degradation template.

        Updates an existing degradation template's attributes.

        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: PatchDegradationTemplateRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: DegradationTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["template_id"] = template_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["page_id"] = page_id

        kwargs["body"] = body

        return self._update_degradation_template_endpoint.call_with_http_info(**kwargs)

    def update_maintenance(
        self,
        page_id: UUID,
        maintenance_id: UUID,
        body: PatchMaintenanceRequest,
        *,
        notify_subscribers: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> Maintenance:
        """Update maintenance.

        Updates an existing maintenance's attributes.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param maintenance_id: The ID of the maintenance.
        :type maintenance_id: UUID
        :type body: PatchMaintenanceRequest
        :param notify_subscribers: Whether to notify page subscribers of the maintenance.
        :type notify_subscribers: bool, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: Maintenance
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        if notify_subscribers is not unset:
            kwargs["notify_subscribers"] = notify_subscribers

        kwargs["maintenance_id"] = maintenance_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_maintenance_endpoint.call_with_http_info(**kwargs)

    def update_maintenance_template(
        self,
        page_id: UUID,
        template_id: UUID,
        body: PatchMaintenanceTemplateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> MaintenanceTemplate:
        """Update maintenance template.

        Updates an existing maintenance template's attributes.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :param template_id: The ID of the degradation or maintenance template.
        :type template_id: UUID
        :type body: PatchMaintenanceTemplateRequest
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user, status_page.
        :type include: str, optional
        :rtype: MaintenanceTemplate
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["template_id"] = template_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_maintenance_template_endpoint.call_with_http_info(**kwargs)

    def update_status_page(
        self,
        page_id: UUID,
        body: PatchStatusPageRequest,
        *,
        delete_subscribers: Union[bool, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> StatusPage:
        """Update status page.

        Updates an existing status page's attributes. To publish and unpublish status pages, use the dedicated `publish <#publish-status-page>`_ and `unpublish <#unpublish-status-page>`_ status page endpoints.

        :param page_id: The ID of the status page.
        :type page_id: UUID
        :type body: PatchStatusPageRequest
        :param delete_subscribers: Whether to delete existing subscribers when updating a status page's type.
        :type delete_subscribers: bool, optional
        :param include: Comma-separated list of resources to include. Supported values: created_by_user, last_modified_by_user.
        :type include: str, optional
        :rtype: StatusPage
        """
        kwargs: Dict[str, Any] = {}
        if delete_subscribers is not unset:
            kwargs["delete_subscribers"] = delete_subscribers

        kwargs["page_id"] = page_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_status_page_endpoint.call_with_http_info(**kwargs)
