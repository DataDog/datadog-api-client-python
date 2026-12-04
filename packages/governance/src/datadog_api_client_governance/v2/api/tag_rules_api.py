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
from datadog_api_client_governance.v2.model.tag_rules_list_response import TagRulesListResponse
from datadog_api_client_governance.v2.model.tag_rule_include import TagRuleInclude
from datadog_api_client_governance.v2.model.tag_rule_source import TagRuleSource
from datadog_api_client_governance.v2.model.tag_rule_response import TagRuleResponse
from datadog_api_client_governance.v2.model.tag_rule_create_request import TagRuleCreateRequest
from datadog_api_client_governance.v2.model.tag_rule_update_request import TagRuleUpdateRequest
from datadog_api_client_governance.v2.model.tag_rule_score_response import TagRuleScoreResponse
from datadog_api_client_governance.version import __version__

_USER_AGENT = package_user_agent("governance", __version__)


class TagRulesApi:
    """
    Tag Rules define rules that govern which tag values are accepted for a given tag key,
    scoped to a particular telemetry source (such as logs, spans, or metrics). Rules can be
    ``blocking`` (data not matching the rule is rejected) or ``surfacing`` (matching data is
    highlighted but not blocked). Each rule reports a compliance ``score`` derived from how
    much recent telemetry adheres to the rule. RUM supports only ``surfacing`` rules.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_tag_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules",
                "operation_id": "create_tag_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TagRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_tag_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules/{rule_id}",
                "operation_id": "delete_tag_rule",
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
                "hard_delete": {
                    "openapi_types": (bool,),
                    "attribute": "hard_delete",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_tag_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules/{rule_id}",
                "operation_id": "get_tag_rule",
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
                "include": {
                    "openapi_types": (TagRuleInclude,),
                    "attribute": "include",
                    "location": "query",
                },
                "ts_start": {
                    "openapi_types": (int,),
                    "attribute": "ts_start",
                    "location": "query",
                },
                "ts_end": {
                    "openapi_types": (int,),
                    "attribute": "ts_end",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_tag_rule_score_endpoint = _Endpoint(
            settings={
                "response_type": (TagRuleScoreResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules/{rule_id}/score",
                "operation_id": "get_tag_rule_score",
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
                "ts_start": {
                    "openapi_types": (int,),
                    "attribute": "ts_start",
                    "location": "query",
                },
                "ts_end": {
                    "openapi_types": (int,),
                    "attribute": "ts_end",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_tag_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TagRulesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules",
                "operation_id": "list_tag_rules",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "include_disabled": {
                    "openapi_types": (bool,),
                    "attribute": "include_disabled",
                    "location": "query",
                },
                "include_deleted": {
                    "openapi_types": (bool,),
                    "attribute": "include_deleted",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (TagRuleInclude,),
                    "attribute": "include",
                    "location": "query",
                },
                "filter_source": {
                    "openapi_types": (TagRuleSource,),
                    "attribute": "filter[source]",
                    "location": "query",
                },
                "ts_start": {
                    "openapi_types": (int,),
                    "attribute": "ts_start",
                    "location": "query",
                },
                "ts_end": {
                    "openapi_types": (int,),
                    "attribute": "ts_end",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_tag_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TagRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/governance/tag_rules/{rule_id}",
                "operation_id": "update_tag_rule",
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
                    "openapi_types": (TagRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_tag_rule(
        self,
        body: TagRuleCreateRequest,
    ) -> TagRuleResponse:
        """Create a tag rule.

        Create a new tag rule for the organization. The caller's organization is derived from
        the authenticated user; cross-organization creation is not supported. Fields such as
        ``rule_id`` , ``version`` , and the timestamp/audit fields are assigned by the server.

        :type body: TagRuleCreateRequest
        :rtype: TagRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_tag_rule_endpoint.call_with_http_info(**kwargs)

    def delete_tag_rule(
        self,
        rule_id: str,
        *,
        hard_delete: Union[bool, UnsetType] = unset,
    ) -> None:
        """Delete a tag rule.

        Delete a tag rule. By default the rule is soft-deleted so it can be recovered later
        and so that historical score data remains queryable. Pass ``hard_delete=true`` to remove
        the rule permanently. Deleting a ``blocking`` rule additionally requires the
        ``telemetry_rules_activate`` permission.

        :param rule_id: The unique identifier of the tag rule to delete.
        :type rule_id: str
        :param hard_delete: Whether to permanently delete the rule instead of performing a soft delete. Defaults to ``false``.
        :type hard_delete: bool, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if hard_delete is not unset:
            kwargs["hard_delete"] = hard_delete

        return self._delete_tag_rule_endpoint.call_with_http_info(**kwargs)

    def get_tag_rule(
        self,
        rule_id: str,
        *,
        include: Union[TagRuleInclude, UnsetType] = unset,
        ts_start: Union[int, UnsetType] = unset,
        ts_end: Union[int, UnsetType] = unset,
    ) -> TagRuleResponse:
        """Get a tag rule.

        Retrieve a single tag rule by ID. Optionally include the rule's current compliance
        score via the ``include=score`` query parameter. Rules belonging to other organizations
        cannot be retrieved.

        :param rule_id: The unique identifier of the tag rule.
        :type rule_id: str
        :param include: Comma-separated list of related resources to include alongside the rule. Currently the only supported value is ``score``.
        :type include: TagRuleInclude, optional
        :param ts_start: Start of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Defaults to approximately 4 hours before the current time for metrics, or 24 hours before the current time for other sources. The API clamps earlier values to this default, regardless of ``ts_end``.
        :type ts_start: int, optional
        :param ts_end: End of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Must be in the past and greater than ``ts_start``.
        :type ts_end: int, optional
        :rtype: TagRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if include is not unset:
            kwargs["include"] = include

        if ts_start is not unset:
            kwargs["ts_start"] = ts_start

        if ts_end is not unset:
            kwargs["ts_end"] = ts_end

        return self._get_tag_rule_endpoint.call_with_http_info(**kwargs)

    def get_tag_rule_score(
        self,
        rule_id: str,
        *,
        ts_start: Union[int, UnsetType] = unset,
        ts_end: Union[int, UnsetType] = unset,
    ) -> TagRuleScoreResponse:
        """Get a tag rule compliance score.

        Retrieve the compliance score for a single tag rule. The score is computed over the
        requested time window (or a source-appropriate default) and represents the percentage of
        telemetry within that window that conforms to the rule. A ``null`` score indicates that
        no relevant telemetry was found.

        :param rule_id: The unique identifier of the tag rule.
        :type rule_id: str
        :param ts_start: Start of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Defaults to approximately 4 hours before the current time for metrics, or 24 hours before the current time for other sources. The API clamps earlier values to this default, regardless of ``ts_end``.
        :type ts_start: int, optional
        :param ts_end: End of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Must be in the past and greater than ``ts_start``.
        :type ts_end: int, optional
        :rtype: TagRuleScoreResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        if ts_start is not unset:
            kwargs["ts_start"] = ts_start

        if ts_end is not unset:
            kwargs["ts_end"] = ts_end

        return self._get_tag_rule_score_endpoint.call_with_http_info(**kwargs)

    def list_tag_rules(
        self,
        *,
        include_disabled: Union[bool, UnsetType] = unset,
        include_deleted: Union[bool, UnsetType] = unset,
        include: Union[TagRuleInclude, UnsetType] = unset,
        filter_source: Union[TagRuleSource, UnsetType] = unset,
        ts_start: Union[int, UnsetType] = unset,
        ts_end: Union[int, UnsetType] = unset,
    ) -> TagRulesListResponse:
        """List tag rules.

        Retrieve all tag rules for the organization. Optionally include disabled or deleted
        rules, filter by telemetry source, and include each rule's current compliance score
        via the ``include=score`` query parameter.

        :param include_disabled: Whether to include rules that are currently disabled. Defaults to ``false``.
        :type include_disabled: bool, optional
        :param include_deleted: Whether to include rules that have been soft-deleted. Defaults to ``false``.
        :type include_deleted: bool, optional
        :param include: Comma-separated list of related resources to include alongside each rule in the response. Currently the only supported value is ``score``.
        :type include: TagRuleInclude, optional
        :param filter_source: Restrict the result set to rules whose source matches the given value.
        :type filter_source: TagRuleSource, optional
        :param ts_start: Start of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Defaults to approximately 4 hours before the current time for metrics, or 24 hours before the current time for other sources. The API clamps earlier values to this default, regardless of ``ts_end``.
        :type ts_start: int, optional
        :param ts_end: End of the time window used for compliance score computation, as a Unix timestamp in milliseconds. Must be in the past and greater than ``ts_start``.
        :type ts_end: int, optional
        :rtype: TagRulesListResponse
        """
        kwargs: Dict[str, Any] = {}
        if include_disabled is not unset:
            kwargs["include_disabled"] = include_disabled

        if include_deleted is not unset:
            kwargs["include_deleted"] = include_deleted

        if include is not unset:
            kwargs["include"] = include

        if filter_source is not unset:
            kwargs["filter_source"] = filter_source

        if ts_start is not unset:
            kwargs["ts_start"] = ts_start

        if ts_end is not unset:
            kwargs["ts_end"] = ts_end

        return self._list_tag_rules_endpoint.call_with_http_info(**kwargs)

    def update_tag_rule(
        self,
        rule_id: str,
        body: TagRuleUpdateRequest,
    ) -> TagRuleResponse:
        """Update a tag rule.

        Update one or more attributes of an existing tag rule. Only the fields supplied in the
        request body are modified; omitted fields retain their current values. The rule's
        ``source`` cannot be changed after creation.
        Promoting a rule from ``surfacing`` to ``blocking`` additionally requires the
        ``telemetry_rules_activate`` permission, and your organization must have access to
        blocking rules. You can't promote RUM rules to ``blocking``.

        :param rule_id: The unique identifier of the tag rule to update.
        :type rule_id: str
        :type body: TagRuleUpdateRequest
        :rtype: TagRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_tag_rule_endpoint.call_with_http_info(**kwargs)
