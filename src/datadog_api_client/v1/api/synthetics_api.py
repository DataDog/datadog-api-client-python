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
from datadog_api_client.v1.model.synthetics_batch_details import SyntheticsBatchDetails
from datadog_api_client.v1.model.synthetics_locations import SyntheticsLocations
from datadog_api_client.v1.model.synthetics_private_location_creation_response import (
    SyntheticsPrivateLocationCreationResponse,
)
from datadog_api_client.v1.model.synthetics_private_location import SyntheticsPrivateLocation
from datadog_api_client.v1.model.synthetics_list_tests_response import SyntheticsListTestsResponse
from datadog_api_client.v1.model.synthetics_test_details_without_steps import SyntheticsTestDetailsWithoutSteps
from datadog_api_client.v1.model.synthetics_api_test import SyntheticsAPITest
from datadog_api_client.v1.model.synthetics_browser_test import SyntheticsBrowserTest
from datadog_api_client.v1.model.synthetics_get_browser_test_latest_results_response import (
    SyntheticsGetBrowserTestLatestResultsResponse,
)
from datadog_api_client.v1.model.synthetics_browser_test_result_full import SyntheticsBrowserTestResultFull
from datadog_api_client.v1.model.synthetics_delete_tests_response import SyntheticsDeleteTestsResponse
from datadog_api_client.v1.model.synthetics_delete_tests_payload import SyntheticsDeleteTestsPayload
from datadog_api_client.v1.model.synthetics_mobile_test import SyntheticsMobileTest
from datadog_api_client.v1.model.synthetics_trigger_ci_tests_response import SyntheticsTriggerCITestsResponse
from datadog_api_client.v1.model.synthetics_trigger_body import SyntheticsTriggerBody
from datadog_api_client.v1.model.synthetics_ci_test_body import SyntheticsCITestBody
from datadog_api_client.v1.model.synthetics_test_uptime import SyntheticsTestUptime
from datadog_api_client.v1.model.synthetics_fetch_uptimes_payload import SyntheticsFetchUptimesPayload
from datadog_api_client.v1.model.synthetics_test_details import SyntheticsTestDetails
from datadog_api_client.v1.model.synthetics_patch_test_body import SyntheticsPatchTestBody
from datadog_api_client.v1.model.synthetics_get_api_test_latest_results_response import (
    SyntheticsGetAPITestLatestResultsResponse,
)
from datadog_api_client.v1.model.synthetics_api_test_result_full import SyntheticsAPITestResultFull
from datadog_api_client.v1.model.synthetics_update_test_pause_status_payload import (
    SyntheticsUpdateTestPauseStatusPayload,
)
from datadog_api_client.v1.model.synthetics_list_global_variables_response import SyntheticsListGlobalVariablesResponse
from datadog_api_client.v1.model.synthetics_global_variable import SyntheticsGlobalVariable
from datadog_api_client.v1.model.synthetics_global_variable_request import SyntheticsGlobalVariableRequest


class SyntheticsApi:
    """
    Synthetic tests use simulated requests and actions so you can monitor the availability and performance of systems and applications. Datadog supports the following types of synthetic tests:

    * `API tests <https://docs.datadoghq.com/synthetics/api_tests/>`_
    * `Browser tests <https://docs.datadoghq.com/synthetics/browser_tests>`_
    * `Network Path tests <https://docs.datadoghq.com/synthetics/network_path_tests/>`_
    * `Mobile Application tests <https://docs.datadoghq.com/synthetics/mobile_app_testing>`_

    You can use the Datadog API to create, manage, and organize tests and test suites programmatically.

    For more information, see the `Synthetic Monitoring documentation <https://docs.datadoghq.com/synthetics/>`_.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_global_variable_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsGlobalVariable,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/variables",
                "operation_id": "create_global_variable",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsGlobalVariableRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_private_location_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsPrivateLocationCreationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/private-locations",
                "operation_id": "create_private_location",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsPrivateLocation,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_synthetics_api_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsAPITest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/api",
                "operation_id": "create_synthetics_api_test",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsAPITest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_synthetics_browser_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsBrowserTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/browser",
                "operation_id": "create_synthetics_browser_test",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsBrowserTest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_synthetics_mobile_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsMobileTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/mobile",
                "operation_id": "create_synthetics_mobile_test",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsMobileTest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_global_variable_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/variables/{variable_id}",
                "operation_id": "delete_global_variable",
                "http_method": "DELETE",
                "version": "v1",
            },
            params_map={
                "variable_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "variable_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_private_location_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/private-locations/{location_id}",
                "operation_id": "delete_private_location",
                "http_method": "DELETE",
                "version": "v1",
            },
            params_map={
                "location_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "location_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_tests_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsDeleteTestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/delete",
                "operation_id": "delete_tests",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsDeleteTestsPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._edit_global_variable_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsGlobalVariable,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/variables/{variable_id}",
                "operation_id": "edit_global_variable",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "variable_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "variable_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsGlobalVariableRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._fetch_uptimes_endpoint = _Endpoint(
            settings={
                "response_type": ([SyntheticsTestUptime],),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/uptimes",
                "operation_id": "fetch_uptimes",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsFetchUptimesPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_api_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsAPITest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/api/{public_id}",
                "operation_id": "get_api_test",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_api_test_latest_results_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsGetAPITestLatestResultsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/{public_id}/results",
                "operation_id": "get_api_test_latest_results",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "from_ts": {
                    "openapi_types": (int,),
                    "attribute": "from_ts",
                    "location": "query",
                },
                "to_ts": {
                    "openapi_types": (int,),
                    "attribute": "to_ts",
                    "location": "query",
                },
                "probe_dc": {
                    "openapi_types": ([str],),
                    "attribute": "probe_dc",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_api_test_result_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsAPITestResultFull,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/{public_id}/results/{result_id}",
                "operation_id": "get_api_test_result",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "result_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "result_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_browser_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsBrowserTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/browser/{public_id}",
                "operation_id": "get_browser_test",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_browser_test_latest_results_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsGetBrowserTestLatestResultsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/browser/{public_id}/results",
                "operation_id": "get_browser_test_latest_results",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "from_ts": {
                    "openapi_types": (int,),
                    "attribute": "from_ts",
                    "location": "query",
                },
                "to_ts": {
                    "openapi_types": (int,),
                    "attribute": "to_ts",
                    "location": "query",
                },
                "probe_dc": {
                    "openapi_types": ([str],),
                    "attribute": "probe_dc",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_browser_test_result_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsBrowserTestResultFull,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/browser/{public_id}/results/{result_id}",
                "operation_id": "get_browser_test_result",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "result_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "result_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_global_variable_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsGlobalVariable,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/variables/{variable_id}",
                "operation_id": "get_global_variable",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "variable_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "variable_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_mobile_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsMobileTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/mobile/{public_id}",
                "operation_id": "get_mobile_test",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_private_location_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsPrivateLocation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/private-locations/{location_id}",
                "operation_id": "get_private_location",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "location_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "location_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_synthetics_ci_batch_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsBatchDetails,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/ci/batch/{batch_id}",
                "operation_id": "get_synthetics_ci_batch",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "batch_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "batch_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_synthetics_default_locations_endpoint = _Endpoint(
            settings={
                "response_type": ([str],),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/settings/default_locations",
                "operation_id": "get_synthetics_default_locations",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsTestDetailsWithoutSteps,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/{public_id}",
                "operation_id": "get_test",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_global_variables_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsListGlobalVariablesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/variables",
                "operation_id": "list_global_variables",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_locations_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsLocations,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/locations",
                "operation_id": "list_locations",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tests_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsListTestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests",
                "operation_id": "list_tests",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page_size",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page_number",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._patch_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsTestDetails,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/{public_id}",
                "operation_id": "patch_test",
                "http_method": "PATCH",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsPatchTestBody,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_tests_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsListTestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/search",
                "operation_id": "search_tests",
                "http_method": "GET",
                "version": "v1",
            },
            params_map={
                "text": {
                    "openapi_types": (str,),
                    "attribute": "text",
                    "location": "query",
                },
                "include_full_config": {
                    "openapi_types": (bool,),
                    "attribute": "include_full_config",
                    "location": "query",
                },
                "facets_only": {
                    "openapi_types": (bool,),
                    "attribute": "facets_only",
                    "location": "query",
                },
                "start": {
                    "openapi_types": (int,),
                    "attribute": "start",
                    "location": "query",
                },
                "count": {
                    "openapi_types": (int,),
                    "attribute": "count",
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

        self._trigger_ci_tests_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsTriggerCITestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/trigger/ci",
                "operation_id": "trigger_ci_tests",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsCITestBody,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._trigger_tests_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsTriggerCITestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/trigger",
                "operation_id": "trigger_tests",
                "http_method": "POST",
                "version": "v1",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsTriggerBody,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_api_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsAPITest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/api/{public_id}",
                "operation_id": "update_api_test",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsAPITest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_browser_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsBrowserTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/browser/{public_id}",
                "operation_id": "update_browser_test",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsBrowserTest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_mobile_test_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsMobileTest,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/mobile/{public_id}",
                "operation_id": "update_mobile_test",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsMobileTest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_private_location_endpoint = _Endpoint(
            settings={
                "response_type": (SyntheticsPrivateLocation,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/private-locations/{location_id}",
                "operation_id": "update_private_location",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "location_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "location_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsPrivateLocation,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_test_pause_status_endpoint = _Endpoint(
            settings={
                "response_type": (bool,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v1/synthetics/tests/{public_id}/status",
                "operation_id": "update_test_pause_status",
                "http_method": "PUT",
                "version": "v1",
            },
            params_map={
                "public_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "public_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SyntheticsUpdateTestPauseStatusPayload,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_global_variable(
        self,
        body: SyntheticsGlobalVariableRequest,
    ) -> SyntheticsGlobalVariable:
        """Create a global variable.

        Create a Synthetic global variable.

        :param body: Details of the global variable to create.
        :type body: SyntheticsGlobalVariableRequest
        :rtype: SyntheticsGlobalVariable
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_global_variable_endpoint.call_with_http_info(**kwargs)

    def create_private_location(
        self,
        body: SyntheticsPrivateLocation,
    ) -> SyntheticsPrivateLocationCreationResponse:
        """Create a private location.

        Create a new Synthetic private location.

        :param body: Details of the private location to create.
        :type body: SyntheticsPrivateLocation
        :rtype: SyntheticsPrivateLocationCreationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_private_location_endpoint.call_with_http_info(**kwargs)

    def create_synthetics_api_test(
        self,
        body: SyntheticsAPITest,
    ) -> SyntheticsAPITest:
        """Create an API test.

        Create a Synthetic API test. Set ``status`` to ``paused`` to create the test
        without enabling scheduled runs. If you omit ``status`` , it defaults to
        ``live``. To verify a paused test, use the Trigger Synthetic tests endpoint
        before enabling scheduled runs.

        :param body: Details of the test to create.
        :type body: SyntheticsAPITest
        :rtype: SyntheticsAPITest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_synthetics_api_test_endpoint.call_with_http_info(**kwargs)

    def create_synthetics_browser_test(
        self,
        body: SyntheticsBrowserTest,
    ) -> SyntheticsBrowserTest:
        """Create a browser test.

        Create a Synthetic browser test and return its configuration. Each step's
        ``type`` determines which fields it accepts in ``params``.

        Set ``status`` to ``paused`` to create the test without enabling scheduled
        runs. If you omit ``status`` , it defaults to ``live``. To verify a paused
        test, pass the returned ``public_id`` to the Trigger Synthetic tests
        endpoint before enabling scheduled runs.

        :param body: Details of the test to create.
        :type body: SyntheticsBrowserTest
        :rtype: SyntheticsBrowserTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_synthetics_browser_test_endpoint.call_with_http_info(**kwargs)

    def create_synthetics_mobile_test(
        self,
        body: SyntheticsMobileTest,
    ) -> SyntheticsMobileTest:
        """Create a mobile test.

        Create a Synthetic mobile test.

        :param body: Details of the test to create.
        :type body: SyntheticsMobileTest
        :rtype: SyntheticsMobileTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_synthetics_mobile_test_endpoint.call_with_http_info(**kwargs)

    def delete_global_variable(
        self,
        variable_id: str,
    ) -> None:
        """Delete a global variable.

        Delete a Synthetic global variable.

        :param variable_id: The ID of the global variable.
        :type variable_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["variable_id"] = variable_id

        return self._delete_global_variable_endpoint.call_with_http_info(**kwargs)

    def delete_private_location(
        self,
        location_id: str,
    ) -> None:
        """Delete a private location.

        Delete a Synthetic private location.

        :param location_id: The ID of the private location.
        :type location_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["location_id"] = location_id

        return self._delete_private_location_endpoint.call_with_http_info(**kwargs)

    def delete_tests(
        self,
        body: SyntheticsDeleteTestsPayload,
    ) -> SyntheticsDeleteTestsResponse:
        """Delete tests.

        Delete multiple Synthetic tests by ID.

        :param body: Public ID list of the Synthetic tests to be deleted.
        :type body: SyntheticsDeleteTestsPayload
        :rtype: SyntheticsDeleteTestsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._delete_tests_endpoint.call_with_http_info(**kwargs)

    def edit_global_variable(
        self,
        variable_id: str,
        body: SyntheticsGlobalVariableRequest,
    ) -> SyntheticsGlobalVariable:
        """Edit a global variable.

        Edit a Synthetic global variable.

        :param variable_id: The ID of the global variable.
        :type variable_id: str
        :param body: Details of the global variable to update.
        :type body: SyntheticsGlobalVariableRequest
        :rtype: SyntheticsGlobalVariable
        """
        kwargs: Dict[str, Any] = {}
        kwargs["variable_id"] = variable_id

        kwargs["body"] = body

        return self._edit_global_variable_endpoint.call_with_http_info(**kwargs)

    def fetch_uptimes(
        self,
        body: SyntheticsFetchUptimesPayload,
    ) -> List[SyntheticsTestUptime]:
        """Fetch uptime for multiple tests.

        Return uptime for one or more Synthetic test public IDs. The start must
        be within the last 460 days and earlier than the end. The end cannot
        fall on a future UTC date. Each request can span up to 365 days.

        :param body: Public ID list of the Synthetic tests and timeframe.
        :type body: SyntheticsFetchUptimesPayload
        :rtype: [SyntheticsTestUptime]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._fetch_uptimes_endpoint.call_with_http_info(**kwargs)

    def get_api_test(
        self,
        public_id: str,
    ) -> SyntheticsAPITest:
        """Get an API test.

        Get the detailed configuration of one Synthetic API test.
        For bulk configuration reads, prefer paginated ``SearchTests`` requests with ``include_full_config=true``.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :rtype: SyntheticsAPITest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        return self._get_api_test_endpoint.call_with_http_info(**kwargs)

    def get_api_test_latest_results(
        self,
        public_id: str,
        *,
        from_ts: Union[int, UnsetType] = unset,
        to_ts: Union[int, UnsetType] = unset,
        probe_dc: Union[List[str], UnsetType] = unset,
    ) -> SyntheticsGetAPITestLatestResultsResponse:
        """Get an API test's latest results summaries.

        Get the last 150 test results summaries for a given Synthetic API test.
        To filter tests across your organization by monitor status, state, or tags, use
        the Search Synthetic tests with filters endpoint.

        :param public_id: The public ID of the test for which to search results for.
        :type public_id: str
        :param from_ts: Timestamp in milliseconds from which to start querying results.
        :type from_ts: int, optional
        :param to_ts: Timestamp in milliseconds up to which to query results.
        :type to_ts: int, optional
        :param probe_dc: Locations for which to query results.
        :type probe_dc: [str], optional
        :rtype: SyntheticsGetAPITestLatestResultsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        if from_ts is not unset:
            kwargs["from_ts"] = from_ts

        if to_ts is not unset:
            kwargs["to_ts"] = to_ts

        if probe_dc is not unset:
            kwargs["probe_dc"] = probe_dc

        return self._get_api_test_latest_results_endpoint.call_with_http_info(**kwargs)

    def get_api_test_result(
        self,
        public_id: str,
        result_id: str,
    ) -> SyntheticsAPITestResultFull:
        """Get an API test result.

        Get a specific full result from a given Synthetic API test.

        :param public_id: The public ID of the API test to which the target result belongs.
        :type public_id: str
        :param result_id: The ID of the result to get.
        :type result_id: str
        :rtype: SyntheticsAPITestResultFull
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["result_id"] = result_id

        return self._get_api_test_result_endpoint.call_with_http_info(**kwargs)

    def get_browser_test(
        self,
        public_id: str,
    ) -> SyntheticsBrowserTest:
        """Get a browser test.

        Get the detailed configuration (including steps) associated with
        a Synthetic browser test.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :rtype: SyntheticsBrowserTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        return self._get_browser_test_endpoint.call_with_http_info(**kwargs)

    def get_browser_test_latest_results(
        self,
        public_id: str,
        *,
        from_ts: Union[int, UnsetType] = unset,
        to_ts: Union[int, UnsetType] = unset,
        probe_dc: Union[List[str], UnsetType] = unset,
    ) -> SyntheticsGetBrowserTestLatestResultsResponse:
        """Get a browser test's latest results summaries.

        Get the last 150 test results summaries for a given Synthetic browser test.
        To filter tests across your organization by monitor status, state, or tags, use
        the Search Synthetic tests with filters endpoint.

        :param public_id: The public ID of the browser test for which to search results
            for.
        :type public_id: str
        :param from_ts: Timestamp in milliseconds from which to start querying results.
        :type from_ts: int, optional
        :param to_ts: Timestamp in milliseconds up to which to query results.
        :type to_ts: int, optional
        :param probe_dc: Locations for which to query results.
        :type probe_dc: [str], optional
        :rtype: SyntheticsGetBrowserTestLatestResultsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        if from_ts is not unset:
            kwargs["from_ts"] = from_ts

        if to_ts is not unset:
            kwargs["to_ts"] = to_ts

        if probe_dc is not unset:
            kwargs["probe_dc"] = probe_dc

        return self._get_browser_test_latest_results_endpoint.call_with_http_info(**kwargs)

    def get_browser_test_result(
        self,
        public_id: str,
        result_id: str,
    ) -> SyntheticsBrowserTestResultFull:
        """Get a browser test result.

        Get a specific full result from a given Synthetic browser test.

        :param public_id: The public ID of the browser test to which the target result
            belongs.
        :type public_id: str
        :param result_id: The ID of the result to get.
        :type result_id: str
        :rtype: SyntheticsBrowserTestResultFull
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["result_id"] = result_id

        return self._get_browser_test_result_endpoint.call_with_http_info(**kwargs)

    def get_global_variable(
        self,
        variable_id: str,
    ) -> SyntheticsGlobalVariable:
        """Get a global variable.

        Get the detailed configuration of a global variable.

        :param variable_id: The ID of the global variable.
        :type variable_id: str
        :rtype: SyntheticsGlobalVariable
        """
        kwargs: Dict[str, Any] = {}
        kwargs["variable_id"] = variable_id

        return self._get_global_variable_endpoint.call_with_http_info(**kwargs)

    def get_mobile_test(
        self,
        public_id: str,
    ) -> SyntheticsMobileTest:
        """Get a mobile test.

        Get the detailed configuration associated with
        a Synthetic mobile test.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :rtype: SyntheticsMobileTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        return self._get_mobile_test_endpoint.call_with_http_info(**kwargs)

    def get_private_location(
        self,
        location_id: str,
    ) -> SyntheticsPrivateLocation:
        """Get a private location.

        Get a Synthetic private location.

        :param location_id: The ID of the private location.
        :type location_id: str
        :rtype: SyntheticsPrivateLocation
        """
        kwargs: Dict[str, Any] = {}
        kwargs["location_id"] = location_id

        return self._get_private_location_endpoint.call_with_http_info(**kwargs)

    def get_synthetics_ci_batch(
        self,
        batch_id: str,
    ) -> SyntheticsBatchDetails:
        """Get details of batch.

        Get the status and individual results of a CI batch. Use the ``batch_id``
        returned by the Trigger tests from CI/CD pipelines endpoint.

        Poll while ``data.status`` is ``in_progress``. The batch has finished when
        ``data.status`` is ``passed`` or ``failed``. Read ``data.results`` for individual
        run statuses.

        :param batch_id: The ID of the batch.
        :type batch_id: str
        :rtype: SyntheticsBatchDetails
        """
        kwargs: Dict[str, Any] = {}
        kwargs["batch_id"] = batch_id

        return self._get_synthetics_ci_batch_endpoint.call_with_http_info(**kwargs)

    def get_synthetics_default_locations(
        self,
    ) -> List[str]:
        """Get the default locations.

        Get the default locations settings.

        :rtype: [str]
        """
        kwargs: Dict[str, Any] = {}
        return self._get_synthetics_default_locations_endpoint.call_with_http_info(**kwargs)

    def get_test(
        self,
        public_id: str,
    ) -> SyntheticsTestDetailsWithoutSteps:
        """Get a test configuration.

        Get the detailed configuration associated with a Synthetic test.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :rtype: SyntheticsTestDetailsWithoutSteps
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        return self._get_test_endpoint.call_with_http_info(**kwargs)

    def list_global_variables(
        self,
    ) -> SyntheticsListGlobalVariablesResponse:
        """Get all global variables.

        Get the list of all Synthetic global variables.

        :rtype: SyntheticsListGlobalVariablesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_global_variables_endpoint.call_with_http_info(**kwargs)

    def list_locations(
        self,
    ) -> SyntheticsLocations:
        """Get all locations (public and private).

        Get the list of public and private locations available for Synthetic
        tests. No arguments required.

        :rtype: SyntheticsLocations
        """
        kwargs: Dict[str, Any] = {}
        return self._list_locations_endpoint.call_with_http_info(**kwargs)

    def list_tests(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SyntheticsListTestsResponse:
        """Get the list of all Synthetic tests.

        Get the list of all Synthetic tests. Set ``page_size`` and ``page_number`` to request a bounded page.
        To filter tests or retrieve monitor status, use the Search Synthetic tests with filters endpoint.
        ``total`` counts matches before pagination and per-test access filtering. The length of ``tests`` is the
        number of entries returned on the requested page. Access filtering can leave a page short or empty even
        when later pages contain tests.

        In paginated responses, ``meta.pagination.next_number`` gives the ``page_number`` for the next request,
        when available.

        :param page_size: Used for pagination. The number of tests returned in the page.
        :type page_size: int, optional
        :param page_number: Used for pagination. Which page you want to retrieve. Starts at zero.
        :type page_number: int, optional
        :rtype: SyntheticsListTestsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_tests_endpoint.call_with_http_info(**kwargs)

    def list_tests_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[SyntheticsTestDetailsWithoutSteps]:
        """Get the list of all Synthetic tests.

        Provide a paginated version of :meth:`list_tests`, returning all items.

        :param page_size: Used for pagination. The number of tests returned in the page.
        :type page_size: int, optional
        :param page_number: Used for pagination. Which page you want to retrieve. Starts at zero.
        :type page_number: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SyntheticsTestDetailsWithoutSteps]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        local_page_size = get_attribute_from_path(kwargs, "page_size", 100)
        endpoint = self._list_tests_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "tests",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def patch_test(
        self,
        public_id: str,
        body: SyntheticsPatchTestBody,
    ) -> SyntheticsTestDetails:
        """Patch a Synthetic test.

        Update and return a saved Synthetic test using JSON Patch.
        Send a ``data`` array of operations. Each operation requires ``op`` and
        ``path``. Use ``add`` , ``remove`` , ``replace`` , or ``test``.

        In patch paths, use field names exactly as they appear in the API JSON,
        even when the SDK uses a different name. For example, use
        ``/options/tick_every`` for the run interval, even if the SDK exposes it
        as ``tickEvery``. Use ``/config/configVariables`` for a Synthetic API test's
        variables.

        To pause or resume scheduled runs without changing other fields, use the
        Pause or start a test endpoint. To change the run interval and resume
        scheduled runs in one request, replace ``/options/tick_every`` and set
        ``/status`` to ``live`` in the same ``data`` array.

        Before editing an assertion or step by array index, retrieve the current
        test configuration to identify the entry you want to change.

        :param public_id: The public ID of the test to patch.
        :type public_id: str
        :param body: An object containing a ``data`` array of `JSON Patch <https://jsonpatch.com/>`_ operations.
        :type body: SyntheticsPatchTestBody
        :rtype: SyntheticsTestDetails
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["body"] = body

        return self._patch_test_endpoint.call_with_http_info(**kwargs)

    def search_tests(
        self,
        *,
        text: Union[str, UnsetType] = unset,
        include_full_config: Union[bool, UnsetType] = unset,
        facets_only: Union[bool, UnsetType] = unset,
        start: Union[int, UnsetType] = unset,
        count: Union[int, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
    ) -> SyntheticsListTestsResponse:
        """Search Synthetic tests with filters.

        Search for Synthetic tests that match the ``text`` query. The response includes monitor health, facet counts,
        and pagination metadata. ``total`` is calculated before access filtering and is capped at 10,000.
        To page through results, increase ``start`` by ``count`` for each request, even when a page is empty, until
        ``start`` reaches ``total``. When ``total`` is 10,000, more tests might match than ``total`` reports. Results can
        change between requests.
        In TypeScript, response-level ``total`` and ``facets`` , and test-level ``monitor_status``
        (known values: ``OK`` , ``Alert`` , ``No Data`` ), are available through ``additionalProperties``.

        :param text: Search query. Space-separated terms are combined with AND.

            * ``status:Alert`` or ``status:OK`` : monitor health.
            * ``state:live`` or ``state:paused`` : whether a test runs.
            * ``type:api`` , ``type:browser`` , or ``type:mobile`` : test type.
            * ``team:<name>`` , ``<key>:<value>`` , or `tag:<key>:<value>`: tags, for example `team:dashboards env:prod`.
            * ``test_criticality:(high OR very_high)`` : tests with high or very high criticality.
            * ``domain:<hostname>`` , for example ``domain:example.com`` : test domain.
            * Free text, for example ``checkout`` : test names.

            ``status:Alert state:live`` matches running tests with alerting monitors. Paused tests can remain alerting.
        :type text: str, optional
        :param include_full_config: If true, include the full configuration, including assertions and multistep API steps.
            If false or omitted, ``config`` contains only a reduced request summary.
            In TypeScript, multistep steps are in ``test.config?.additionalProperties?.steps``.
        :type include_full_config: bool, optional
        :param facets_only: If true, return facet counts with an empty ``tests`` array and ``total`` set to 0.
        :type facets_only: bool, optional
        :param start: Zero-based result offset. Increase by ``count`` for each page, even if fewer tests are returned.
        :type start: int, optional
        :param count: Maximum number of tests per page. Access restrictions can return fewer tests or none,
            even when more tests match.
        :type count: int, optional
        :param sort: Sort by ``<field>,<direction>`` , where direction is ``asc`` or ``desc`` (for example, ``name,asc`` ).
            Supported fields include ``name`` , ``status`` , ``tags`` , ``triggered`` , ``created`` , ``modified`` , ``priority`` ,
            ``muted_elapsed`` , ``muted_left`` , ``creator`` , ``type`` , ``domain`` , and ``triage_score``.
            ``test_criticality`` is an alias for ``triage_score``.
            ``triggered,desc`` sorts by the most recent monitor trigger time ( ``last_triggered_ts`` ).
        :type sort: str, optional
        :rtype: SyntheticsListTestsResponse
        """
        kwargs: Dict[str, Any] = {}
        if text is not unset:
            kwargs["text"] = text

        if include_full_config is not unset:
            kwargs["include_full_config"] = include_full_config

        if facets_only is not unset:
            kwargs["facets_only"] = facets_only

        if start is not unset:
            kwargs["start"] = start

        if count is not unset:
            kwargs["count"] = count

        if sort is not unset:
            kwargs["sort"] = sort

        return self._search_tests_endpoint.call_with_http_info(**kwargs)

    def trigger_ci_tests(
        self,
        body: SyntheticsCITestBody,
    ) -> SyntheticsTriggerCITestsResponse:
        """Trigger tests from CI/CD pipelines.

        Trigger Synthetic tests from a CI/CD pipeline. For on-demand runs outside
        CI/CD, use the Trigger Synthetic tests endpoint.

        Pass the run IDs in ``results[].result_id`` to the Poll for test results
        endpoint to check whether each run passed or failed.

        :param body: Details of the test to trigger.
        :type body: SyntheticsCITestBody
        :rtype: SyntheticsTriggerCITestsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._trigger_ci_tests_endpoint.call_with_http_info(**kwargs)

    def trigger_tests(
        self,
        body: SyntheticsTriggerBody,
    ) -> SyntheticsTriggerCITestsResponse:
        """Trigger Synthetic tests.

        Trigger on-demand runs for one or more saved Synthetic tests by public ID.
        Without overrides, each test runs with its saved configuration.
        To trigger runs from CI, use the Trigger tests from CI/CD pipelines endpoint.

        The response returns run IDs in ``results[].result_id``. A test can return
        more than one run ID. Use the Poll for test results endpoint to check
        whether each run passed or failed.

        :param body: The identifiers of the tests to trigger.
        :type body: SyntheticsTriggerBody
        :rtype: SyntheticsTriggerCITestsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._trigger_tests_endpoint.call_with_http_info(**kwargs)

    def update_api_test(
        self,
        public_id: str,
        body: SyntheticsAPITest,
    ) -> SyntheticsAPITest:
        """Edit an API test.

        Save and return the updated configuration of a Synthetic API test.
        Include all required configuration fields, even if they are unchanged.
        To change specific fields, use the Patch a Synthetic test endpoint.

        To accept several HTTP status codes, use a ``statusCode`` assertion with
        ``matches`` and a string pattern.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :param body: New test details to be saved.
        :type body: SyntheticsAPITest
        :rtype: SyntheticsAPITest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["body"] = body

        return self._update_api_test_endpoint.call_with_http_info(**kwargs)

    def update_browser_test(
        self,
        public_id: str,
        body: SyntheticsBrowserTest,
    ) -> SyntheticsBrowserTest:
        """Edit a browser test.

        Save and return the updated configuration of a Synthetic browser test.
        Include all required configuration fields, even if they are unchanged.
        To change specific fields, use the Patch a Synthetic test endpoint.

        Omit ``steps`` to keep the current steps. If you include ``steps`` , send
        the full list of steps you want to save. Send ``steps: []`` to clear all
        steps.

        :param public_id: The public ID of the test to edit.
        :type public_id: str
        :param body: New test details to be saved.
        :type body: SyntheticsBrowserTest
        :rtype: SyntheticsBrowserTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["body"] = body

        return self._update_browser_test_endpoint.call_with_http_info(**kwargs)

    def update_mobile_test(
        self,
        public_id: str,
        body: SyntheticsMobileTest,
    ) -> SyntheticsMobileTest:
        """Edit a mobile test.

        Edit the configuration of a Synthetic mobile test.

        :param public_id: The public ID of the test to get details from.
        :type public_id: str
        :param body: New test details to be saved.
        :type body: SyntheticsMobileTest
        :rtype: SyntheticsMobileTest
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["body"] = body

        return self._update_mobile_test_endpoint.call_with_http_info(**kwargs)

    def update_private_location(
        self,
        location_id: str,
        body: SyntheticsPrivateLocation,
    ) -> SyntheticsPrivateLocation:
        """Edit a private location.

        Edit a Synthetic private location.

        :param location_id: The ID of the private location.
        :type location_id: str
        :param body: Details of the private location to be updated.
        :type body: SyntheticsPrivateLocation
        :rtype: SyntheticsPrivateLocation
        """
        kwargs: Dict[str, Any] = {}
        kwargs["location_id"] = location_id

        kwargs["body"] = body

        return self._update_private_location_endpoint.call_with_http_info(**kwargs)

    def update_test_pause_status(
        self,
        public_id: str,
        body: SyntheticsUpdateTestPauseStatusPayload,
    ) -> bool:
        """Pause or start a test.

        Change whether a saved Synthetic test runs on a schedule. Set ``new_status``
        to ``live`` to enable scheduled runs or ``paused`` to stop them. To start an
        on-demand run without changing the schedule, use the Trigger Synthetic
        tests endpoint.

        :param public_id: The public ID of the Synthetic test to update.
        :type public_id: str
        :param body: Status to set the given Synthetic test to.
        :type body: SyntheticsUpdateTestPauseStatusPayload
        :rtype: bool
        """
        kwargs: Dict[str, Any] = {}
        kwargs["public_id"] = public_id

        kwargs["body"] = body

        return self._update_test_pause_status_endpoint.call_with_http_info(**kwargs)
