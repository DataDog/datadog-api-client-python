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
)
from datadog_api_client.v2.model.application_security_waf_custom_rule_list_response import (
    ApplicationSecurityWafCustomRuleListResponse,
)
from datadog_api_client.v2.model.application_security_waf_custom_rule_response import (
    ApplicationSecurityWafCustomRuleResponse,
)
from datadog_api_client.v2.model.application_security_waf_custom_rule_create_request import (
    ApplicationSecurityWafCustomRuleCreateRequest,
)
from datadog_api_client.v2.model.application_security_waf_custom_rule_update_request import (
    ApplicationSecurityWafCustomRuleUpdateRequest,
)
from datadog_api_client.v2.model.application_security_waf_exclusion_filters_response import (
    ApplicationSecurityWafExclusionFiltersResponse,
)
from datadog_api_client.v2.model.application_security_waf_exclusion_filter_response import (
    ApplicationSecurityWafExclusionFilterResponse,
)
from datadog_api_client.v2.model.application_security_waf_exclusion_filter_create_request import (
    ApplicationSecurityWafExclusionFilterCreateRequest,
)
from datadog_api_client.v2.model.application_security_waf_exclusion_filter_update_request import (
    ApplicationSecurityWafExclusionFilterUpdateRequest,
)
from datadog_api_client.v2.model.application_security_policy_list_response import ApplicationSecurityPolicyListResponse
from datadog_api_client.v2.model.application_security_policy_response import ApplicationSecurityPolicyResponse
from datadog_api_client.v2.model.application_security_policy_create_request import (
    ApplicationSecurityPolicyCreateRequest,
)
from datadog_api_client.v2.model.application_security_policy_update_request import (
    ApplicationSecurityPolicyUpdateRequest,
)
from datadog_api_client.v2.model.application_security_data_scanners_response import (
    ApplicationSecurityDataScannersResponse,
)
from datadog_api_client.v2.model.application_security_data_scanner_response import (
    ApplicationSecurityDataScannerResponse,
)
from datadog_api_client.v2.model.application_security_data_scanner_create_request import (
    ApplicationSecurityDataScannerCreateRequest,
)
from datadog_api_client.v2.model.application_security_data_scanner_update_request import (
    ApplicationSecurityDataScannerUpdateRequest,
)
from datadog_api_client.v2.model.application_security_services_response import ApplicationSecurityServicesResponse


class ApplicationSecurityApi:
    """
    `Datadog Application Security <https://docs.datadoghq.com/security/application_security/>`_ provides protection against
    application-level attacks that aim to exploit code-level vulnerabilities,
    such as Server-Side-Request-Forgery (SSRF), SQL injection, Log4Shell, and
    Reflected Cross-Site-Scripting (XSS). You can monitor and protect apps
    hosted directly on a server, Docker, Kubernetes, Amazon ECS, and (for
    supported languages) AWS Fargate.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_application_security_data_scanner_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityDataScannerResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/application_security/data_scanners",
                "operation_id": "create_application_security_data_scanner",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityDataScannerCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_application_security_waf_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/custom_rules",
                "operation_id": "create_application_security_waf_custom_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityWafCustomRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_application_security_waf_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/exclusion_filters",
                "operation_id": "create_application_security_waf_exclusion_filter",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityWafExclusionFilterCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_application_security_waf_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/policies",
                "operation_id": "create_application_security_waf_policy",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityPolicyCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_application_security_data_scanner_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/application_security/data_scanners/{scanner_id}",
                "operation_id": "delete_application_security_data_scanner",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "scanner_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "scanner_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_application_security_waf_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/custom_rules/{custom_rule_id}",
                "operation_id": "delete_application_security_waf_custom_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "custom_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "custom_rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_application_security_waf_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/exclusion_filters/{exclusion_filter_id}",
                "operation_id": "delete_application_security_waf_exclusion_filter",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "exclusion_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "exclusion_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_application_security_waf_policy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/policies/{policy_id}",
                "operation_id": "delete_application_security_waf_policy",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "policy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_application_security_data_scanner_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityDataScannerResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/application_security/data_scanners/{scanner_id}",
                "operation_id": "get_application_security_data_scanner",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "scanner_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "scanner_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_application_security_waf_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/custom_rules/{custom_rule_id}",
                "operation_id": "get_application_security_waf_custom_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "custom_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "custom_rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_application_security_waf_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/exclusion_filters/{exclusion_filter_id}",
                "operation_id": "get_application_security_waf_exclusion_filter",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "exclusion_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "exclusion_filter_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_application_security_waf_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/policies/{policy_id}",
                "operation_id": "get_application_security_waf_policy",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "policy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_asm_service_by_name_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityServicesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/asm/services/{service_filter}",
                "operation_id": "get_asm_service_by_name",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "service_filter": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "service_filter",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_application_security_data_scanners_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityDataScannersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/application_security/data_scanners",
                "operation_id": "list_application_security_data_scanners",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_application_security_waf_custom_rules_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafCustomRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/custom_rules",
                "operation_id": "list_application_security_waf_custom_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_application_security_waf_exclusion_filters_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafExclusionFiltersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/exclusion_filters",
                "operation_id": "list_application_security_waf_exclusion_filters",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_application_security_waf_policies_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityPolicyListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/policies",
                "operation_id": "list_application_security_waf_policies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_env": {
                    "openapi_types": (str,),
                    "attribute": "filter[env]",
                    "location": "query",
                },
                "filter_service": {
                    "openapi_types": (str,),
                    "attribute": "filter[service]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_application_security_data_scanner_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityDataScannerResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/application_security/data_scanners/{scanner_id}",
                "operation_id": "update_application_security_data_scanner",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "scanner_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "scanner_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityDataScannerUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_application_security_waf_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/custom_rules/{custom_rule_id}",
                "operation_id": "update_application_security_waf_custom_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "custom_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "custom_rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityWafCustomRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_application_security_waf_exclusion_filter_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityWafExclusionFilterResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/exclusion_filters/{exclusion_filter_id}",
                "operation_id": "update_application_security_waf_exclusion_filter",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "exclusion_filter_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "exclusion_filter_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityWafExclusionFilterUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_application_security_waf_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ApplicationSecurityPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/asm/waf/policies/{policy_id}",
                "operation_id": "update_application_security_waf_policy",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "policy_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ApplicationSecurityPolicyUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_application_security_data_scanner(
        self,
        body: ApplicationSecurityDataScannerCreateRequest,
    ) -> ApplicationSecurityDataScannerResponse:
        """Create an API data scanner.

        Create a custom sensitive data scanner for the API endpoints of the organization.
        The server generates the scanner ID. New scanners start enabled.
        The scanner needs a ``name`` , ``tags`` with ``category`` and ``type`` , and at least one of ``key`` or ``value``.

        :param body: The definition of the new custom API data scanner.
        :type body: ApplicationSecurityDataScannerCreateRequest
        :rtype: ApplicationSecurityDataScannerResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_application_security_data_scanner_endpoint.call_with_http_info(**kwargs)

    def create_application_security_waf_custom_rule(
        self,
        body: ApplicationSecurityWafCustomRuleCreateRequest,
    ) -> ApplicationSecurityWafCustomRuleResponse:
        """Create a WAF custom rule.

        Create a new WAF custom rule with the given parameters.
        The server generates the rule ID; any ``id`` sent in the request is ignored.
        If another rule has the same name, the new rule is renamed to ``<name> - N``.
        Making a ``business_logic`` rule blocking returns a 403.

        :param body: The definition of the new WAF Custom Rule.
        :type body: ApplicationSecurityWafCustomRuleCreateRequest
        :rtype: ApplicationSecurityWafCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_application_security_waf_custom_rule_endpoint.call_with_http_info(**kwargs)

    def create_application_security_waf_exclusion_filter(
        self,
        body: ApplicationSecurityWafExclusionFilterCreateRequest,
    ) -> ApplicationSecurityWafExclusionFilterResponse:
        """Create a WAF exclusion filter.

        Create a new WAF exclusion filter with the given parameters.
        The server generates the exclusion filter ID; any ``id`` sent in the request is ignored.

        A request matched by an exclusion filter will be ignored by the Application Security WAF product.
        Go to https://app.datadoghq.com/security/appsec/passlist to review existing exclusion filters (also called passlist entries).

        :param body: The definition of the new WAF exclusion filter.
        :type body: ApplicationSecurityWafExclusionFilterCreateRequest
        :rtype: ApplicationSecurityWafExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_application_security_waf_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def create_application_security_waf_policy(
        self,
        body: ApplicationSecurityPolicyCreateRequest,
    ) -> ApplicationSecurityPolicyResponse:
        """Create a WAF Policy.

        Create a new WAF policy. The server generates the policy ID; any ``id`` sent in the request is ignored.
        Set ``basedOn`` to clone an existing policy.

        :param body: The new WAF policy.
        :type body: ApplicationSecurityPolicyCreateRequest
        :rtype: ApplicationSecurityPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_application_security_waf_policy_endpoint.call_with_http_info(**kwargs)

    def delete_application_security_data_scanner(
        self,
        scanner_id: str,
    ) -> None:
        """Delete an API data scanner.

        Delete a custom API data scanner by its identifier.
        Datadog default scanners can't be deleted: the request returns ``400``. Turn a default scanner off with
        ``UpdateApplicationSecurityDataScanner`` and ``is_enabled`` set to ``false`` instead.
        An unknown identifier returns ``404``.

        :param scanner_id: The identifier of the API data scanner.
        :type scanner_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scanner_id"] = scanner_id

        return self._delete_application_security_data_scanner_endpoint.call_with_http_info(**kwargs)

    def delete_application_security_waf_custom_rule(
        self,
        custom_rule_id: str,
    ) -> None:
        """Delete a WAF Custom Rule.

        Delete a specific WAF custom rule.

        :param custom_rule_id: The ID of the custom rule.
        :type custom_rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["custom_rule_id"] = custom_rule_id

        return self._delete_application_security_waf_custom_rule_endpoint.call_with_http_info(**kwargs)

    def delete_application_security_waf_exclusion_filter(
        self,
        exclusion_filter_id: str,
    ) -> None:
        """Delete a WAF exclusion filter.

        Delete a specific WAF exclusion filter using its identifier.

        :param exclusion_filter_id: The identifier of the WAF exclusion filter.
        :type exclusion_filter_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exclusion_filter_id"] = exclusion_filter_id

        return self._delete_application_security_waf_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def delete_application_security_waf_policy(
        self,
        policy_id: str,
    ) -> None:
        """Delete a WAF Policy.

        Delete a specific WAF policy.

        :param policy_id: The ID of the policy.
        :type policy_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._delete_application_security_waf_policy_endpoint.call_with_http_info(**kwargs)

    def get_application_security_data_scanner(
        self,
        scanner_id: str,
    ) -> ApplicationSecurityDataScannerResponse:
        """Get an API data scanner.

        Get one API data scanner, default or custom, by its identifier.
        An unknown identifier returns ``404``.

        :param scanner_id: The identifier of the API data scanner.
        :type scanner_id: str
        :rtype: ApplicationSecurityDataScannerResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scanner_id"] = scanner_id

        return self._get_application_security_data_scanner_endpoint.call_with_http_info(**kwargs)

    def get_application_security_waf_custom_rule(
        self,
        custom_rule_id: str,
    ) -> ApplicationSecurityWafCustomRuleResponse:
        """Get a WAF custom rule.

        Retrieve a WAF custom rule by ID.

        :param custom_rule_id: The ID of the custom rule.
        :type custom_rule_id: str
        :rtype: ApplicationSecurityWafCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["custom_rule_id"] = custom_rule_id

        return self._get_application_security_waf_custom_rule_endpoint.call_with_http_info(**kwargs)

    def get_application_security_waf_exclusion_filter(
        self,
        exclusion_filter_id: str,
    ) -> ApplicationSecurityWafExclusionFilterResponse:
        """Get a WAF exclusion filter.

        Retrieve a specific WAF exclusion filter using its identifier.

        :param exclusion_filter_id: The identifier of the WAF exclusion filter.
        :type exclusion_filter_id: str
        :rtype: ApplicationSecurityWafExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exclusion_filter_id"] = exclusion_filter_id

        return self._get_application_security_waf_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def get_application_security_waf_policy(
        self,
        policy_id: str,
    ) -> ApplicationSecurityPolicyResponse:
        """Get a WAF Policy.

        Retrieve a WAF policy by ID.

        :param policy_id: The ID of the policy.
        :type policy_id: str
        :rtype: ApplicationSecurityPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._get_application_security_waf_policy_endpoint.call_with_http_info(**kwargs)

    def get_asm_service_by_name(
        self,
        service_filter: str,
    ) -> ApplicationSecurityServicesResponse:
        """Get Application Security details for a service.

        Retrieve Application Security details for services matching the given name.
        Returns Application Security activation, compatibility, and product enablement
        information for each matching ``(service, environment)`` pair, along with a count
        of services that have Application Security Management (Threats) enabled.

        :param service_filter: The name of the service to retrieve Application Security details for.
            Returns all matching services across environments.
        :type service_filter: str
        :rtype: ApplicationSecurityServicesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["service_filter"] = service_filter

        return self._get_asm_service_by_name_endpoint.call_with_http_info(**kwargs)

    def list_application_security_data_scanners(
        self,
    ) -> ApplicationSecurityDataScannersResponse:
        """List all API data scanners.

        List every sensitive data scanner applied to the API endpoints of the organization: the Datadog default
        scanners, with the organization's changes, then the organization's custom scanners.

        The list is complete. It is not paginated and accepts no pagination parameters: one response always holds
        every scanner of the organization.

        :rtype: ApplicationSecurityDataScannersResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_application_security_data_scanners_endpoint.call_with_http_info(**kwargs)

    def list_application_security_waf_custom_rules(
        self,
    ) -> ApplicationSecurityWafCustomRuleListResponse:
        """List all WAF custom rules.

        Retrieve a list of WAF custom rule.

        :rtype: ApplicationSecurityWafCustomRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_application_security_waf_custom_rules_endpoint.call_with_http_info(**kwargs)

    def list_application_security_waf_exclusion_filters(
        self,
    ) -> ApplicationSecurityWafExclusionFiltersResponse:
        """List all WAF exclusion filters.

        Retrieve a list of WAF exclusion filters.

        :rtype: ApplicationSecurityWafExclusionFiltersResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_application_security_waf_exclusion_filters_endpoint.call_with_http_info(**kwargs)

    def list_application_security_waf_policies(
        self,
        *,
        filter_env: Union[str, UnsetType] = unset,
        filter_service: Union[str, UnsetType] = unset,
    ) -> ApplicationSecurityPolicyListResponse:
        """List all WAF policies.

        Retrieve a list of WAF policies.

        :param filter_env: Return only the WAF policy applied to this environment and service. Ignored unless ``filter[service]`` is also set.
        :type filter_env: str, optional
        :param filter_service: Return only the WAF policy applied to this environment and service. Ignored unless ``filter[env]`` is also set.
        :type filter_service: str, optional
        :rtype: ApplicationSecurityPolicyListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_env is not unset:
            kwargs["filter_env"] = filter_env

        if filter_service is not unset:
            kwargs["filter_service"] = filter_service

        return self._list_application_security_waf_policies_endpoint.call_with_http_info(**kwargs)

    def update_application_security_data_scanner(
        self,
        scanner_id: str,
        body: ApplicationSecurityDataScannerUpdateRequest,
    ) -> ApplicationSecurityDataScannerResponse:
        """Update an API data scanner.

        Replace an API data scanner by its identifier.

        For a custom scanner, every attribute is replaced, so send the full scanner: ``name`` , ``tags`` with ``category``
        and ``type`` , at least one of ``key`` or ``value`` , and ``is_enabled``.
        For a Datadog default scanner, only ``is_enabled`` is applied: use it to turn the scanner on or off.
        The other attributes are ignored.

        ``is_enabled`` is always required, so a missing field never turns a scanner off.
        An unknown identifier returns ``404``.

        :param scanner_id: The identifier of the API data scanner.
        :type scanner_id: str
        :param body: The API data scanner attributes that replace the current ones.
        :type body: ApplicationSecurityDataScannerUpdateRequest
        :rtype: ApplicationSecurityDataScannerResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["scanner_id"] = scanner_id

        kwargs["body"] = body

        return self._update_application_security_data_scanner_endpoint.call_with_http_info(**kwargs)

    def update_application_security_waf_custom_rule(
        self,
        custom_rule_id: str,
        body: ApplicationSecurityWafCustomRuleUpdateRequest,
    ) -> ApplicationSecurityWafCustomRuleResponse:
        """Update a WAF Custom Rule.

        Update a specific WAF custom Rule.
        Returns the Custom Rule object when the request is successful.
        If no custom rule has the given ID, the rule is created with that ID.
        Creating it this way with an unknown policy identifier returns a 404.
        Making a ``business_logic`` rule blocking returns a 403.

        :param custom_rule_id: The ID of the custom rule.
        :type custom_rule_id: str
        :param body: New definition of the WAF Custom Rule.
        :type body: ApplicationSecurityWafCustomRuleUpdateRequest
        :rtype: ApplicationSecurityWafCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["custom_rule_id"] = custom_rule_id

        kwargs["body"] = body

        return self._update_application_security_waf_custom_rule_endpoint.call_with_http_info(**kwargs)

    def update_application_security_waf_exclusion_filter(
        self,
        exclusion_filter_id: str,
        body: ApplicationSecurityWafExclusionFilterUpdateRequest,
    ) -> ApplicationSecurityWafExclusionFilterResponse:
        """Update a WAF exclusion filter.

        Update a specific WAF exclusion filter using its identifier.
        The request body replaces the whole exclusion filter: attributes left out are cleared, and the identifier
        in the path is used instead of ``data.id``. The creation metadata is kept.
        Returns the exclusion filter object when the request is successful.

        :param exclusion_filter_id: The identifier of the WAF exclusion filter.
        :type exclusion_filter_id: str
        :param body: The exclusion filter to update.
        :type body: ApplicationSecurityWafExclusionFilterUpdateRequest
        :rtype: ApplicationSecurityWafExclusionFilterResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["exclusion_filter_id"] = exclusion_filter_id

        kwargs["body"] = body

        return self._update_application_security_waf_exclusion_filter_endpoint.call_with_http_info(**kwargs)

    def update_application_security_waf_policy(
        self,
        policy_id: str,
        body: ApplicationSecurityPolicyUpdateRequest,
    ) -> ApplicationSecurityPolicyResponse:
        """Update a WAF Policy.

        Update a specific WAF policy.
        Returns the policy object when the request is successful.

        :param policy_id: The ID of the policy.
        :type policy_id: str
        :param body: New WAF policy.
        :type body: ApplicationSecurityPolicyUpdateRequest
        :rtype: ApplicationSecurityPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        kwargs["body"] = body

        return self._update_application_security_waf_policy_endpoint.call_with_http_info(**kwargs)
