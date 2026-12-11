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
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rules_response import SecurityIaCCustomRulesResponse
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_platform import SecurityIaCCustomRulePlatform
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_response import SecurityIaCCustomRuleResponse
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_create_request import (
    SecurityIaCCustomRuleCreateRequest,
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_response import (
    SecurityIaCCustomRuleValidationResponse,
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_validation_request import (
    SecurityIaCCustomRuleValidationRequest,
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_update_request import (
    SecurityIaCCustomRuleUpdateRequest,
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_publish_request import (
    SecurityIaCCustomRulePublishRequest,
)
from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revisions_response import (
    SecurityIaCCustomRuleRevisionsResponse,
)
from datadog_api_client_code_security.version import __version__

_USER_AGENT = package_user_agent("code-security", __version__)


class CodeSecurityApi:
    """
    Manage the configuration of Code Security, such as custom IaC (Infrastructure as Code) rules written in Rego.
    See `Code Security <https://docs.datadoghq.com/security/code_security/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules",
                "operation_id": "create_security_ia_c_custom_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityIaCCustomRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/{rule_id}",
                "operation_id": "delete_security_ia_c_custom_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/{rule_id}",
                "operation_id": "get_security_ia_c_custom_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_ia_c_custom_rule_revisions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleRevisionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/{rule_id}/revisions",
                "operation_id": "list_security_ia_c_custom_rule_revisions",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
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
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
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

        self._list_security_ia_c_custom_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules",
                "operation_id": "list_security_ia_c_custom_rules",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_platform": {
                    "openapi_types": (SecurityIaCCustomRulePlatform,),
                    "attribute": "filter[platform]",
                    "location": "query",
                },
                "filter_provider": {
                    "openapi_types": (str,),
                    "attribute": "filter[provider]",
                    "location": "query",
                },
                "filter_is_published": {
                    "openapi_types": (bool,),
                    "attribute": "filter[is_published]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._publish_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/{rule_id}/publish",
                "operation_id": "publish_security_ia_c_custom_rule",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityIaCCustomRulePublishRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/{rule_id}",
                "operation_id": "update_security_ia_c_custom_rule",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityIaCCustomRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_security_ia_c_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityIaCCustomRuleValidationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/code_security/iac_custom_rules/validate",
                "operation_id": "validate_security_ia_c_custom_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityIaCCustomRuleValidationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_security_ia_c_custom_rule(
        self,
        body: SecurityIaCCustomRuleCreateRequest,
    ) -> SecurityIaCCustomRuleResponse:
        """Create an IaC custom rule.

        Create a custom IaC (Infrastructure as Code) rule written in Rego, and store its first revision.
        The rule is created as a draft, which scans skip.
        Publish it with ``PATCH /api/v2/security/code_security/iac_custom_rules/{rule_id}/publish``.
        A request that sets ``is_published`` returns ``400``.
        Check the Rego with ``POST /api/v2/security/code_security/iac_custom_rules/validate`` before you create the rule.
        The request returns ``409`` when a rule with the same ID exists.

        :type body: SecurityIaCCustomRuleCreateRequest
        :rtype: SecurityIaCCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_ia_c_custom_rule(
        self,
        rule_id: str,
    ) -> None:
        """Delete an IaC custom rule.

        Delete a custom IaC (Infrastructure as Code) rule and all its revisions.
        Scans stop running the rule.
        The deletion is permanent.
        To stop a rule and keep it, unpublish it with ``PATCH /api/v2/security/code_security/iac_custom_rules/{rule_id}/publish``.

        :param rule_id: The ID of the IaC custom rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_ia_c_custom_rule(
        self,
        rule_id: str,
    ) -> SecurityIaCCustomRuleResponse:
        """Get an IaC custom rule.

        Get a custom IaC (Infrastructure as Code) rule and its current revision.
        Use ``GET /api/v2/security/code_security/iac_custom_rules`` to search rules.
        Use ``GET /api/v2/security/code_security/iac_custom_rules/{rule_id}/revisions`` to get the previous revisions.

        :param rule_id: The ID of the IaC custom rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type rule_id: str
        :rtype: SecurityIaCCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)

    def list_security_ia_c_custom_rule_revisions(
        self,
        rule_id: str,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SecurityIaCCustomRuleRevisionsResponse:
        """List the revisions of an IaC custom rule.

        List the stored revisions of a custom IaC (Infrastructure as Code) rule, newest first.
        Each create, update, and publication change stores one revision.
        Results are paginated with ``page[size]`` and ``page[number]``.
        ``meta.page.total_filtered_count`` is the number of revisions of the rule, across all pages.
        Revisions show only the fields that the API exposes.
        To restore the exposed fields of a revision, send them to
        ``PATCH /api/v2/security/code_security/iac_custom_rules/{rule_id}`` :
        the fields that the API doesn't expose (overrides, framework associations, aggregation, and test files)
        keep their current values,
        and a ``sample_file`` replaces all the test files of the rule.
        There is no operation that restores a whole revision.

        :param rule_id: The ID of the IaC custom rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type rule_id: str
        :param page_size: The number of revisions per page, between 1 and 100.
        :type page_size: int, optional
        :param page_number: The page to return, starting at ``0``.
        :type page_number: int, optional
        :rtype: SecurityIaCCustomRuleRevisionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_ia_c_custom_rule_revisions_endpoint.call_with_http_info(**kwargs)

    def list_security_ia_c_custom_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_platform: Union[SecurityIaCCustomRulePlatform, UnsetType] = unset,
        filter_provider: Union[str, UnsetType] = unset,
        filter_is_published: Union[bool, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
    ) -> SecurityIaCCustomRulesResponse:
        """List IaC custom rules.

        List the custom IaC (Infrastructure as Code) rules of your organization, with the current revision of each rule.
        The list doesn't include the Datadog default rules.
        Use this operation to search rules, and ``GET /api/v2/security/code_security/iac_custom_rules/{rule_id}`` to get a rule by ID.
        Results are sorted by rule ID and paginated with ``page[size]`` and ``page[number]``.
        ``meta.page.total_filtered_count`` is the number of rules that match the filters, across all pages.

        :param page_size: The number of rules per page, between 1 and 1000.
        :type page_size: int, optional
        :param page_number: The page to return, starting at ``0``.
        :type page_number: int, optional
        :param filter_platform: Return only the rules of this platform.
        :type filter_platform: SecurityIaCCustomRulePlatform, optional
        :param filter_provider: Return only the rules of this provider, for example ``aws``. The match ignores case.
        :type filter_provider: str, optional
        :param filter_is_published: Set to ``true`` to return only published rules, or ``false`` to return only drafts.
        :type filter_is_published: bool, optional
        :param filter_query: Return only the rules whose ID, name, description, or provider contains this text.
            The match ignores case.
        :type filter_query: str, optional
        :rtype: SecurityIaCCustomRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_platform is not unset:
            kwargs["filter_platform"] = filter_platform

        if filter_provider is not unset:
            kwargs["filter_provider"] = filter_provider

        if filter_is_published is not unset:
            kwargs["filter_is_published"] = filter_is_published

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        return self._list_security_ia_c_custom_rules_endpoint.call_with_http_info(**kwargs)

    def publish_security_ia_c_custom_rule(
        self,
        rule_id: str,
        body: SecurityIaCCustomRulePublishRequest,
    ) -> SecurityIaCCustomRuleResponse:
        """Publish or unpublish an IaC custom rule.

        Publish a custom IaC (Infrastructure as Code) rule so that scans run it, or unpublish it so that scans skip it.
        Set ``is_published`` to ``true`` to publish, and to ``false`` to unpublish.
        Before it publishes the rule, the API compiles its Rego.
        If compilation fails, the request returns ``400`` with the errors in ``detail`` and stores nothing.
        A rule whose ``platform`` doesn't support custom rules can't be published.
        First, set a supported ``platform`` with ``PATCH /api/v2/security/code_security/iac_custom_rules/{rule_id}``.
        The operation stores a new revision only when the publication state changes.
        A request that doesn't change the state returns the rule unchanged.
        The request returns ``409`` when the body ``id`` doesn't match the ``rule_id`` path parameter,
        or when another request changes the rule at the same time. In that case, get the rule again and retry.

        :param rule_id: The ID of the IaC custom rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type rule_id: str
        :type body: SecurityIaCCustomRulePublishRequest
        :rtype: SecurityIaCCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._publish_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_ia_c_custom_rule(
        self,
        rule_id: str,
        body: SecurityIaCCustomRuleUpdateRequest,
    ) -> SecurityIaCCustomRuleResponse:
        """Update an IaC custom rule.

        Update a custom IaC (Infrastructure as Code) rule by storing a new revision.
        The request sets only the fields that the API exposes.
        Attributes that the request omits keep their current values, and so do the fields that the API doesn't
        expose: overrides, framework associations, aggregation, and test files.
        A ``sample_file`` replaces all the test files of the rule with that one sample.
        Set ``provider`` , ``cwe_id`` , or ``sample_file`` to an empty string to remove it.
        The new revision runs in scans when the rule is published.
        When the new revision is published, the API compiles its Rego first.
        If compilation fails, the request returns ``400`` with the errors in ``detail`` and stores nothing.
        A published rule whose ``platform`` doesn't support custom rules can't be updated or published.
        Unpublish it first, or set a supported ``platform`` in the same request.
        To change only the publication state, use ``PATCH /api/v2/security/code_security/iac_custom_rules/{rule_id}/publish``.
        The request returns ``409`` when the body ``id`` doesn't match the ``rule_id`` path parameter,
        or when another request changes the rule at the same time. In that case, get the rule again and retry.

        :param rule_id: The ID of the IaC custom rule, for example ``custom-terraform-aws-s3-bucket-without-encryption``.
        :type rule_id: str
        :type body: SecurityIaCCustomRuleUpdateRequest
        :rtype: SecurityIaCCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)

    def validate_security_ia_c_custom_rule(
        self,
        body: SecurityIaCCustomRuleValidationRequest,
    ) -> SecurityIaCCustomRuleValidationResponse:
        """Validate an IaC custom rule.

        Compile a Rego rule for an IaC (Infrastructure as Code) platform.
        When the request has a ``sample_file`` , the operation also runs the rule on that file and returns what it detects.
        This operation doesn't store anything, so use it to check a rule before you create or update it.
        ``is_valid`` is ``true`` when the rule compiles and runs without errors.
        An empty ``findings`` list with a ``sample_file`` means that the rule matches nothing in that file.
        When the scanner doesn't finish within 30 seconds, the operation returns ``200`` with ``is_valid`` set to ``false``
        and an entry in ``errors`` whose ``code`` is ``scanner_timeout``.

        :type body: SecurityIaCCustomRuleValidationRequest
        :rtype: SecurityIaCCustomRuleValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._validate_security_ia_c_custom_rule_endpoint.call_with_http_info(**kwargs)
