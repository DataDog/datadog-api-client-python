# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_flaky_tests_management_policies_response import (
    TestOptimizationFlakyTestsManagementPoliciesResponse,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_flaky_tests_management_policies_update_request import (
    TestOptimizationFlakyTestsManagementPoliciesUpdateRequest,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_flaky_tests_management_policies_get_request import (
    TestOptimizationFlakyTestsManagementPoliciesGetRequest,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_delete_service_settings_request import (
    TestOptimizationDeleteServiceSettingsRequest,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_service_settings_response import (
    TestOptimizationServiceSettingsResponse,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_update_service_settings_request import (
    TestOptimizationUpdateServiceSettingsRequest,
)
from datadog_api_client_test_optimization.v2.model.test_optimization_get_service_settings_request import (
    TestOptimizationGetServiceSettingsRequest,
)
from datadog_api_client_test_optimization.v2.model.update_flaky_tests_response import UpdateFlakyTestsResponse
from datadog_api_client_test_optimization.v2.model.update_flaky_tests_request import UpdateFlakyTestsRequest
from datadog_api_client_test_optimization.v2.model.flaky_tests_search_response import FlakyTestsSearchResponse
from datadog_api_client_test_optimization.v2.model.flaky_tests_search_request import FlakyTestsSearchRequest
from datadog_api_client_test_optimization.v2.model.flaky_test import FlakyTest
from datadog_api_client_test_optimization.version import __version__

_USER_AGENT = package_user_agent("test-optimization", __version__)


class TestOptimizationApi:
    """
    Search and manage flaky tests through Test Optimization. See the `Test Optimization page <https://docs.datadoghq.com/tests/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._delete_test_optimization_service_settings_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/ci/test-optimization/settings/service",
                "operation_id": "delete_test_optimization_service_settings",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TestOptimizationDeleteServiceSettingsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_flaky_tests_management_policies_endpoint = _Endpoint(
            settings={
                "response_type": (TestOptimizationFlakyTestsManagementPoliciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/ci/test-optimization/settings/policies",
                "operation_id": "get_flaky_tests_management_policies",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TestOptimizationFlakyTestsManagementPoliciesGetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._get_test_optimization_service_settings_endpoint = _Endpoint(
            settings={
                "response_type": (TestOptimizationServiceSettingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/ci/test-optimization/settings/service",
                "operation_id": "get_test_optimization_service_settings",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TestOptimizationGetServiceSettingsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_flaky_tests_endpoint = _Endpoint(
            settings={
                "response_type": (FlakyTestsSearchResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/test/flaky-test-management/tests",
                "operation_id": "search_flaky_tests",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "openapi_types": (FlakyTestsSearchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_flaky_tests_endpoint = _Endpoint(
            settings={
                "response_type": (UpdateFlakyTestsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/test/flaky-test-management/tests",
                "operation_id": "update_flaky_tests",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (UpdateFlakyTestsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_flaky_tests_management_policies_endpoint = _Endpoint(
            settings={
                "response_type": (TestOptimizationFlakyTestsManagementPoliciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/ci/test-optimization/settings/policies",
                "operation_id": "update_flaky_tests_management_policies",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TestOptimizationFlakyTestsManagementPoliciesUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_test_optimization_service_settings_endpoint = _Endpoint(
            settings={
                "response_type": (TestOptimizationServiceSettingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/ci/test-optimization/settings/service",
                "operation_id": "update_test_optimization_service_settings",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TestOptimizationUpdateServiceSettingsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def delete_test_optimization_service_settings(
        self,
        body: TestOptimizationDeleteServiceSettingsRequest,
    ) -> None:
        """Delete Test Optimization service settings.

        Delete Test Optimization settings for a specific service identified by repository, service name, and environment.

        :type body: TestOptimizationDeleteServiceSettingsRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._delete_test_optimization_service_settings_endpoint.call_with_http_info(**kwargs)

    def get_flaky_tests_management_policies(
        self,
        body: TestOptimizationFlakyTestsManagementPoliciesGetRequest,
    ) -> TestOptimizationFlakyTestsManagementPoliciesResponse:
        """Get Flaky Tests Management policies.

        Retrieve Flaky Tests Management repository-level policies for the given repository.

        :type body: TestOptimizationFlakyTestsManagementPoliciesGetRequest
        :rtype: TestOptimizationFlakyTestsManagementPoliciesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._get_flaky_tests_management_policies_endpoint.call_with_http_info(**kwargs)

    def get_test_optimization_service_settings(
        self,
        body: TestOptimizationGetServiceSettingsRequest,
    ) -> TestOptimizationServiceSettingsResponse:
        """Get Test Optimization service settings.

        Retrieve Test Optimization settings for a specific service identified by repository, service name, and environment.

        :type body: TestOptimizationGetServiceSettingsRequest
        :rtype: TestOptimizationServiceSettingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._get_test_optimization_service_settings_endpoint.call_with_http_info(**kwargs)

    def search_flaky_tests(
        self,
        *,
        body: Union[FlakyTestsSearchRequest, UnsetType] = unset,
    ) -> FlakyTestsSearchResponse:
        """Search flaky tests.

        List endpoint returning flaky tests from Flaky Test Management. Results are paginated.

        The response includes comprehensive test information including:

        * Test identification and metadata (module, suite, name)
        * Flaky state and categorization
        * First and last flake occurrences (timestamp, branch, commit SHA)
        * Test execution statistics from the last 7 days (failure rate)
        * Pipeline impact metrics (failed pipelines count, total lost time)
        * Complete status change history (optional, ordered from most recent to oldest)

        Set ``include_history`` to ``true`` in the request to receive the status change history for each test.
        History is disabled by default for better performance.

        Results support filtering by various facets including service, environment, repository, branch, and test state.

        :type body: FlakyTestsSearchRequest, optional
        :rtype: FlakyTestsSearchResponse
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        return self._search_flaky_tests_endpoint.call_with_http_info(**kwargs)

    def search_flaky_tests_with_pagination(
        self,
        *,
        body: Union[FlakyTestsSearchRequest, UnsetType] = unset,
    ) -> collections.abc.Iterable[FlakyTest]:
        """Search flaky tests.

        Provide a paginated version of :meth:`search_flaky_tests`, returning all items.

        :type body: FlakyTestsSearchRequest, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[FlakyTest]
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.data.attributes.page.limit", 10)
        endpoint = self._search_flaky_tests_endpoint
        set_attribute_from_path(kwargs, "body.data.attributes.page.limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "body.data.attributes.page.cursor",
            "cursor_path": "meta.pagination.next_page",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_flaky_tests(
        self,
        body: UpdateFlakyTestsRequest,
    ) -> UpdateFlakyTestsResponse:
        """Update flaky test states.

        Update the state of multiple flaky tests in Flaky Test Management.

        :type body: UpdateFlakyTestsRequest
        :rtype: UpdateFlakyTestsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_flaky_tests_endpoint.call_with_http_info(**kwargs)

    def update_flaky_tests_management_policies(
        self,
        body: TestOptimizationFlakyTestsManagementPoliciesUpdateRequest,
    ) -> TestOptimizationFlakyTestsManagementPoliciesResponse:
        """Update Flaky Tests Management policies.

        Partially update Flaky Tests Management repository-level policies for the given repository.
        Only provided policy blocks are updated; omitted blocks are left unchanged.

        :type body: TestOptimizationFlakyTestsManagementPoliciesUpdateRequest
        :rtype: TestOptimizationFlakyTestsManagementPoliciesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_flaky_tests_management_policies_endpoint.call_with_http_info(**kwargs)

    def update_test_optimization_service_settings(
        self,
        body: TestOptimizationUpdateServiceSettingsRequest,
    ) -> TestOptimizationServiceSettingsResponse:
        """Update Test Optimization service settings.

        Partially update Test Optimization settings for a specific service identified by repository, service name, and environment.
        Only provided fields are updated; setting a field to ``null`` is a no-op.
        To reset a setting to inherit from the repository level, use the corresponding ``<setting>_inherit`` field.
        The ``pr_comments_enabled`` field is ignored as it cannot be overridden at the service level.

        :type body: TestOptimizationUpdateServiceSettingsRequest
        :rtype: TestOptimizationServiceSettingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_test_optimization_service_settings_endpoint.call_with_http_info(**kwargs)
