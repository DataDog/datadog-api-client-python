# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    datetime,
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_list_response import (
    SecurityAgentSituationalKnowledgeListResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_non_deleted_status import (
    SecurityAgentSituationalKnowledgeNonDeletedStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_response import (
    SecurityAgentSituationalKnowledgeResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_request import (
    SecurityAgentSituationalKnowledgeRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_counts_response import (
    SecurityAgentSituationalKnowledgeCountsResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_group_by import (
    SecurityAgentSituationalKnowledgeGroupBy,
)
from datadog_api_client.v2.model.security_agent_investigations_list_response import (
    SecurityAgentInvestigationsListResponse,
)
from datadog_api_client.v2.model.security_agent_investigation_response import SecurityAgentInvestigationResponse
from datadog_api_client.v2.model.security_agent_investigation_create_request import (
    SecurityAgentInvestigationCreateRequest,
)
from datadog_api_client.v2.model.security_agent_investigation_counts_response import (
    SecurityAgentInvestigationCountsResponse,
)
from datadog_api_client.v2.model.security_agent_investigation_count_field import SecurityAgentInvestigationCountField
from datadog_api_client.v2.model.security_agent_investigation_field import SecurityAgentInvestigationField
from datadog_api_client.v2.model.security_agent_outreach_policy_response import SecurityAgentOutreachPolicyResponse
from datadog_api_client.v2.model.security_agent_outreach_mode_response import SecurityAgentOutreachModeResponse
from datadog_api_client.v2.model.security_agent_outreach_mode_update_request import (
    SecurityAgentOutreachModeUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_outreach_domain_add_request import SecurityAgentOutreachDomainAddRequest
from datadog_api_client.v2.model.security_agent_outreach_rules_update_request import (
    SecurityAgentOutreachRulesUpdateRequest,
)


class BitsSecurityAnalystApi:
    """
    Use the Bits Security Analyst endpoints to start investigations of your Cloud SIEM signals, find their
    investigations, read an investigation's verdict and findings, and count investigations.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._add_security_agent_outreach_policy_domain_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentOutreachPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/outreach_policy/allowed_domains",
                "operation_id": "add_security_agent_outreach_policy_domain",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentOutreachDomainAddRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._count_security_agent_investigations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentInvestigationCountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/investigations/count",
                "operation_id": "count_security_agent_investigations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "field": {
                    "required": True,
                    "openapi_types": (SecurityAgentInvestigationCountField,),
                    "attribute": "field",
                    "location": "query",
                },
                "filter_title": {
                    "openapi_types": (str,),
                    "attribute": "filter[title]",
                    "location": "query",
                },
                "filter_from": {
                    "openapi_types": (str,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (str,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "filter_verdict": {
                    "openapi_types": (str,),
                    "attribute": "filter[verdict]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_id]",
                    "location": "query",
                },
                "filter_rule_type": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_type]",
                    "location": "query",
                },
                "filter_signal_severity": {
                    "openapi_types": (str,),
                    "attribute": "filter[signal_severity]",
                    "location": "query",
                },
                "filter_signal_source": {
                    "openapi_types": (str,),
                    "attribute": "filter[signal_source]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_entity": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._create_security_agent_investigation_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentInvestigationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/investigations",
                "operation_id": "create_security_agent_investigation",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentInvestigationCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge",
                "operation_id": "create_security_agent_situational_knowledge",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentSituationalKnowledgeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge/{knowledge_id}",
                "operation_id": "delete_security_agent_situational_knowledge",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "knowledge_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "knowledge_id",
                    "location": "path",
                },
                "expected_version": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "expected_version",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_agent_investigation_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentInvestigationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/investigations/{investigation_id}",
                "operation_id": "get_security_agent_investigation",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "investigation_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "investigation_id",
                    "location": "path",
                },
                "fields_investigations": {
                    "openapi_types": ([SecurityAgentInvestigationField],),
                    "attribute": "fields[investigations]",
                    "location": "query",
                    "collection_format": "csv",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_agent_outreach_policy_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentOutreachPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/outreach_policy",
                "operation_id": "get_security_agent_outreach_policy",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge/{knowledge_id}",
                "operation_id": "get_security_agent_situational_knowledge",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "knowledge_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "knowledge_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_agent_situational_knowledge_counts_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeCountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge/counts",
                "operation_id": "get_security_agent_situational_knowledge_counts",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "q": {
                    "openapi_types": (str,),
                    "attribute": "q",
                    "location": "query",
                },
                "status": {
                    "openapi_types": (SecurityAgentSituationalKnowledgeNonDeletedStatus,),
                    "attribute": "status",
                    "location": "query",
                },
                "author_uuid": {
                    "openapi_types": ([str],),
                    "attribute": "author_uuid",
                    "location": "query",
                    "collection_format": "multi",
                },
                "knowledge_id": {
                    "openapi_types": ([str],),
                    "attribute": "knowledge_id",
                    "location": "query",
                    "collection_format": "multi",
                },
                "expires_before": {
                    "openapi_types": (datetime,),
                    "attribute": "expires_before",
                    "location": "query",
                },
                "expires_after": {
                    "openapi_types": (datetime,),
                    "attribute": "expires_after",
                    "location": "query",
                },
                "group_by": {
                    "required": True,
                    "validation": {
                        "min_items": 1,
                    },
                    "openapi_types": ([SecurityAgentSituationalKnowledgeGroupBy],),
                    "attribute": "group_by",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_agent_investigations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentInvestigationsListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/investigations",
                "operation_id": "list_security_agent_investigations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_signal_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[signal_id]",
                    "location": "query",
                },
                "filter_title": {
                    "openapi_types": (str,),
                    "attribute": "filter[title]",
                    "location": "query",
                },
                "filter_from": {
                    "openapi_types": (str,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "openapi_types": (str,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "filter_verdict": {
                    "openapi_types": (str,),
                    "attribute": "filter[verdict]",
                    "location": "query",
                },
                "filter_state": {
                    "openapi_types": (str,),
                    "attribute": "filter[state]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_id]",
                    "location": "query",
                },
                "filter_rule_type": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_type]",
                    "location": "query",
                },
                "filter_signal_severity": {
                    "openapi_types": (str,),
                    "attribute": "filter[signal_severity]",
                    "location": "query",
                },
                "filter_signal_source": {
                    "openapi_types": (str,),
                    "attribute": "filter[signal_source]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_entity": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge",
                "operation_id": "list_security_agent_situational_knowledge",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "q": {
                    "openapi_types": (str,),
                    "attribute": "q",
                    "location": "query",
                },
                "status": {
                    "openapi_types": (SecurityAgentSituationalKnowledgeNonDeletedStatus,),
                    "attribute": "status",
                    "location": "query",
                },
                "author_uuid": {
                    "openapi_types": ([str],),
                    "attribute": "author_uuid",
                    "location": "query",
                    "collection_format": "multi",
                },
                "knowledge_id": {
                    "openapi_types": ([str],),
                    "attribute": "knowledge_id",
                    "location": "query",
                    "collection_format": "multi",
                },
                "expires_before": {
                    "openapi_types": (datetime,),
                    "attribute": "expires_before",
                    "location": "query",
                },
                "expires_after": {
                    "openapi_types": (datetime,),
                    "attribute": "expires_after",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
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
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._remove_security_agent_outreach_policy_domain_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentOutreachPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/outreach_policy/allowed_domains/{domain}",
                "operation_id": "remove_security_agent_outreach_policy_domain",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "domain": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "domain",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._update_security_agent_outreach_mode_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentOutreachModeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/outreach_policy",
                "operation_id": "update_security_agent_outreach_mode",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentOutreachModeUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_outreach_policy_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentOutreachPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/outreach_policy/rules",
                "operation_id": "update_security_agent_outreach_policy_rules",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentOutreachRulesUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/analyst_situational_knowledge/{knowledge_id}",
                "operation_id": "update_security_agent_situational_knowledge",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "knowledge_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "knowledge_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentSituationalKnowledgeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def add_security_agent_outreach_policy_domain(
        self,
        body: SecurityAgentOutreachDomainAddRequest,
    ) -> SecurityAgentOutreachPolicyResponse:
        """Add an allowed outreach domain.

        Add one allowed email domain. User outreach is only sent to users whose email domain is allowed. The
        domain must be a fully qualified domain name, like ``example.com`` ; it is lowercased before being stored.
        An organization can allow at most 20 domains.

        :param body: The email domain to allow.
        :type body: SecurityAgentOutreachDomainAddRequest
        :rtype: SecurityAgentOutreachPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._add_security_agent_outreach_policy_domain_endpoint.call_with_http_info(**kwargs)

    def count_security_agent_investigations(
        self,
        field: SecurityAgentInvestigationCountField,
        *,
        filter_title: Union[str, UnsetType] = unset,
        filter_from: Union[str, UnsetType] = unset,
        filter_to: Union[str, UnsetType] = unset,
        filter_verdict: Union[str, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_type: Union[str, UnsetType] = unset,
        filter_signal_severity: Union[str, UnsetType] = unset,
        filter_signal_source: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_entity: Union[str, UnsetType] = unset,
    ) -> SecurityAgentInvestigationCountsResponse:
        """Count Bits Security Analyst investigations.

        Count completed Bits Security Analyst investigations by the values of one field. Buckets are sorted by
        ascending count. With ``field=entity`` or ``field=signal_source`` , an investigation counts in the bucket of
        each of its entities or sources.

        :param field: Field to count completed investigations by.
        :type field: SecurityAgentInvestigationCountField
        :param filter_title: Only investigations whose signal title contains this text, case-insensitive.
        :type filter_title: str, optional
        :param filter_from: Only investigations last updated at or after this time, as RFC 3339 or milliseconds since the epoch.
        :type filter_from: str, optional
        :param filter_to: Only investigations last updated at or before this time, as RFC 3339 or milliseconds since the epoch.
        :type filter_to: str, optional
        :param filter_verdict: Only investigations with one of these verdicts: ``benign`` , ``suspicious`` , or ``malicious``.
            Comma-separated values; an investigation matches any of them.
        :type filter_verdict: str, optional
        :param filter_rule_id: Only investigations of signals from one of these detection rule IDs. Comma-separated values; an
            investigation matches any of them.
        :type filter_rule_id: str, optional
        :param filter_rule_type: Only investigations of signals from detection rules of one of these types, as returned by the count with
            ``field=rule_type``. Comma-separated values; an investigation matches any of them.
        :type filter_rule_type: str, optional
        :param filter_signal_severity: Only investigations of signals with one of these severities: ``info`` , ``low`` , ``medium`` , ``high`` , or ``critical``.
            Comma-separated values; an investigation matches any of them.
        :type filter_signal_severity: str, optional
        :param filter_signal_source: Only investigations of signals from one of these sources, as returned by the count with
            ``field=signal_source``. Comma-separated values; an investigation matches any of them.
        :type filter_signal_source: str, optional
        :param filter_tags: Only investigations whose signal has all of these tags, written ``key:value``. Comma-separated values; an
            investigation must have every one of them.
        :type filter_tags: str, optional
        :param filter_entity: Only investigations whose signal has all of these entities. Write each entity as ``attribute:value`` , matching the
            values returned by the count endpoint with ``field=entity``. Comma-separated values; an investigation must have
            every one of them.
        :type filter_entity: str, optional
        :rtype: SecurityAgentInvestigationCountsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["field"] = field

        if filter_title is not unset:
            kwargs["filter_title"] = filter_title

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if filter_verdict is not unset:
            kwargs["filter_verdict"] = filter_verdict

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_type is not unset:
            kwargs["filter_rule_type"] = filter_rule_type

        if filter_signal_severity is not unset:
            kwargs["filter_signal_severity"] = filter_signal_severity

        if filter_signal_source is not unset:
            kwargs["filter_signal_source"] = filter_signal_source

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_entity is not unset:
            kwargs["filter_entity"] = filter_entity

        return self._count_security_agent_investigations_endpoint.call_with_http_info(**kwargs)

    def create_security_agent_investigation(
        self,
        body: SecurityAgentInvestigationCreateRequest,
    ) -> SecurityAgentInvestigationResponse:
        """Create a Bits Security Analyst investigation.

        Start a Bits Security Analyst investigation of a signal, or get its investigation if it already has one.

        If the signal already has an investigation, in any state, the response has its latest investigation.
        Otherwise, an investigation starts, and the response has the new investigation in the ``investigating`` state.
        Set ``rerun`` to ``true`` to start a new investigation of a signal that already has one. If the signal's
        investigation is still running, the response has that investigation, and no new one starts.
        While the investigation is ``investigating`` , the response has a ``Retry-After`` header.
        The investigation is available right away from ``GET /api/v2/security_monitoring/security_agent/investigations/{investigation_id}``.

        The response doesn't have the investigation's content: ``conclusion`` , ``signal`` , ``key_entities`` , ``key_evidence`` ,
        ``steps`` , and ``response_suggestions``. To get these attributes, get the investigation by its ID.

        This endpoint is rate limited to 30 requests per minute per organization. Every investigation it starts,
        including a rerun, counts toward the organization's monthly investigation limit. Starting an investigation
        returns ``429`` with the code ``monthly_limit_reached`` after the organization reaches that limit.

        :type body: SecurityAgentInvestigationCreateRequest
        :rtype: SecurityAgentInvestigationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_investigation_endpoint.call_with_http_info(**kwargs)

    def create_security_agent_situational_knowledge(
        self,
        body: SecurityAgentSituationalKnowledgeRequest,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Create a situational knowledge entry.

        Create a situational knowledge entry. The server assigns its ``knowledge_id``. A new entry's ``status`` must be
        ``enabled`` or ``disabled``.

        :param body: The entry to create.
        :type body: SecurityAgentSituationalKnowledgeRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
        *,
        expected_version: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Delete a situational knowledge entry.

        Delete a situational knowledge entry and return it with status ``deleted``. Deleting a deleted entry changes
        nothing.

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :param expected_version: The version of the entry the caller reviewed. When set, the request fails with ``409`` if the entry changed
            since.
        :type expected_version: int, optional
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        if expected_version is not unset:
            kwargs["expected_version"] = expected_version

        return self._delete_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_investigation(
        self,
        investigation_id: str,
        *,
        fields_investigations: Union[List[SecurityAgentInvestigationField], UnsetType] = unset,
    ) -> SecurityAgentInvestigationResponse:
        """Get a Bits Security Analyst investigation.

        Get a Bits Security Analyst investigation by its ID, with its verdict, conclusion, evidence, steps, and
        response suggestions. To also get the full reasoning behind the verdict, the analysis of each step, the
        process trees, or the context knowledge the verdict used, request ``verdict_reasoning`` , ``step_details`` ,
        ``process_lineage`` , or ``context_knowledge`` in ``fields[investigations]``. While the investigation is running,
        the response has a ``Retry-After`` header.

        :param investigation_id: The ID of the investigation, as returned by the list.
        :type investigation_id: str
        :param fields_investigations: Attributes to return, comma-separated. Defaults to every attribute except ``verdict_reasoning`` ,
            ``step_details`` , ``process_lineage`` , and ``context_knowledge`` , which are only returned when requested.
        :type fields_investigations: [SecurityAgentInvestigationField], optional
        :rtype: SecurityAgentInvestigationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["investigation_id"] = investigation_id

        if fields_investigations is not unset:
            kwargs["fields_investigations"] = fields_investigations

        return self._get_security_agent_investigation_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_outreach_policy(
        self,
    ) -> SecurityAgentOutreachPolicyResponse:
        """Get the user outreach policy.

        Get the organization's user outreach policy for Bits Security Analyst: the outreach mode, the per-rule
        automation state, the allowed email domains that user outreach can be sent to, and, for the caller, domains
        that could be allowed next.

        :rtype: SecurityAgentOutreachPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_security_agent_outreach_policy_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Get a situational knowledge entry.

        Get one situational knowledge entry. Returns ``404`` for an entry the list does not return, such as a deleted
        entry.

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._get_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_situational_knowledge_counts(
        self,
        group_by: List[SecurityAgentSituationalKnowledgeGroupBy],
        *,
        q: Union[str, UnsetType] = unset,
        status: Union[SecurityAgentSituationalKnowledgeNonDeletedStatus, UnsetType] = unset,
        author_uuid: Union[List[str], UnsetType] = unset,
        knowledge_id: Union[List[str], UnsetType] = unset,
        expires_before: Union[datetime, UnsetType] = unset,
        expires_after: Union[datetime, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeCountsResponse:
        """Count situational knowledge entries.

        Count the organization's situational knowledge entries that match the filters, grouped by the ``group_by``
        fields. Returns one bucket per combination of the grouped values, at most 50 buckets, largest first.

        :param group_by: The fields to group by. Repeat the parameter to group by several fields.
        :type group_by: [SecurityAgentSituationalKnowledgeGroupBy]
        :param q: Keyword filter on title and content, at most 256 bytes. Matches partial words, reordered words, and small
            typos.
        :type q: str, optional
        :param status: Only return entries with this status. When omitted, returns entries of every status except ``deleted``.
        :type status: SecurityAgentSituationalKnowledgeNonDeletedStatus, optional
        :param author_uuid: Only return entries saved by one of these users. Repeat the parameter for several users, at most 100.
        :type author_uuid: [str], optional
        :param knowledge_id: Only return the entries with these IDs. Repeat the parameter for several entries, at most 100. IDs with no
            matching entry are left out.
        :type knowledge_id: [str], optional
        :param expires_before: Only return entries that expire strictly before this time. Entries that never expire are left out.
        :type expires_before: datetime, optional
        :param expires_after: Only return entries that expire at or after this time, and entries that never expire.
        :type expires_after: datetime, optional
        :rtype: SecurityAgentSituationalKnowledgeCountsResponse
        """
        kwargs: Dict[str, Any] = {}
        if q is not unset:
            kwargs["q"] = q

        if status is not unset:
            kwargs["status"] = status

        if author_uuid is not unset:
            kwargs["author_uuid"] = author_uuid

        if knowledge_id is not unset:
            kwargs["knowledge_id"] = knowledge_id

        if expires_before is not unset:
            kwargs["expires_before"] = expires_before

        if expires_after is not unset:
            kwargs["expires_after"] = expires_after

        kwargs["group_by"] = group_by

        return self._get_security_agent_situational_knowledge_counts_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_investigations(
        self,
        *,
        filter_signal_id: Union[str, UnsetType] = unset,
        filter_title: Union[str, UnsetType] = unset,
        filter_from: Union[str, UnsetType] = unset,
        filter_to: Union[str, UnsetType] = unset,
        filter_verdict: Union[str, UnsetType] = unset,
        filter_state: Union[str, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_type: Union[str, UnsetType] = unset,
        filter_signal_severity: Union[str, UnsetType] = unset,
        filter_signal_source: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_entity: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentInvestigationsListResponse:
        """List Bits Security Analyst investigations.

        List Bits Security Analyst investigations.

        Without ``filter[signal_id]`` , returns the latest investigation of each signal, filtered, sorted, and paginated.
        With ``filter[signal_id]`` , returns every investigation of that signal, newest first. When the signal has no
        investigation, the first page carries ``meta.reason`` , which says why.

        :param filter_signal_id: List every investigation of this signal, newest first. Accepts the signal ID in its V1 form, which starts
            with ``AQ`` , or in its longer V3 form, which starts with ``Aw``. Investigations carry the V1 form, so their
            ``signal_id`` can differ from the ID you pass. Can't be combined with other filters or with ``sort``.
        :type filter_signal_id: str, optional
        :param filter_title: Only investigations whose signal title contains this text, case-insensitive.
        :type filter_title: str, optional
        :param filter_from: Only investigations last updated at or after this time, as RFC 3339 or milliseconds since the epoch.
        :type filter_from: str, optional
        :param filter_to: Only investigations last updated at or before this time, as RFC 3339 or milliseconds since the epoch.
        :type filter_to: str, optional
        :param filter_verdict: Only investigations with one of these verdicts: ``benign`` , ``suspicious`` , or ``malicious``.
            Comma-separated values; an investigation matches any of them.
        :type filter_verdict: str, optional
        :param filter_state: Only investigations in one of these states: ``investigating`` or ``completed``. Investigations reported as
            ``failed`` match ``investigating``. Comma-separated values; an investigation matches any of them.
        :type filter_state: str, optional
        :param filter_rule_id: Only investigations of signals from one of these detection rule IDs. Comma-separated values; an
            investigation matches any of them.
        :type filter_rule_id: str, optional
        :param filter_rule_type: Only investigations of signals from detection rules of one of these types, as returned by the count with
            ``field=rule_type``. Comma-separated values; an investigation matches any of them.
        :type filter_rule_type: str, optional
        :param filter_signal_severity: Only investigations of signals with one of these severities: ``info`` , ``low`` , ``medium`` , ``high`` , or ``critical``.
            Comma-separated values; an investigation matches any of them.
        :type filter_signal_severity: str, optional
        :param filter_signal_source: Only investigations of signals from one of these sources, as returned by the count with
            ``field=signal_source``. Comma-separated values; an investigation matches any of them.
        :type filter_signal_source: str, optional
        :param filter_tags: Only investigations whose signal has all of these tags, written ``key:value``. Comma-separated values; an
            investigation must have every one of them.
        :type filter_tags: str, optional
        :param filter_entity: Only investigations whose signal has all of these entities. Write each entity as ``attribute:value`` , matching the
            values returned by the count endpoint with ``field=entity``. Comma-separated values; an investigation must have
            every one of them.
        :type filter_entity: str, optional
        :param sort: Sort field, prefixed with ``-`` for descending: ``updated_at`` , ``severity`` , ``verdict`` , ``rule_id`` , or ``signal_title``.
            Defaults to ``-updated_at``. ``verdict`` sorts by severity ( ``benign`` , ``suspicious`` , ``malicious`` ), so ``-verdict`` puts
            ``malicious`` first.
        :type sort: str, optional
        :param page_number: Page number, starting at 1.
        :type page_number: int, optional
        :param page_size: Number of investigations per page.
        :type page_size: int, optional
        :rtype: SecurityAgentInvestigationsListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_signal_id is not unset:
            kwargs["filter_signal_id"] = filter_signal_id

        if filter_title is not unset:
            kwargs["filter_title"] = filter_title

        if filter_from is not unset:
            kwargs["filter_from"] = filter_from

        if filter_to is not unset:
            kwargs["filter_to"] = filter_to

        if filter_verdict is not unset:
            kwargs["filter_verdict"] = filter_verdict

        if filter_state is not unset:
            kwargs["filter_state"] = filter_state

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_type is not unset:
            kwargs["filter_rule_type"] = filter_rule_type

        if filter_signal_severity is not unset:
            kwargs["filter_signal_severity"] = filter_signal_severity

        if filter_signal_source is not unset:
            kwargs["filter_signal_source"] = filter_signal_source

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_entity is not unset:
            kwargs["filter_entity"] = filter_entity

        if sort is not unset:
            kwargs["sort"] = sort

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_investigations_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_situational_knowledge(
        self,
        *,
        q: Union[str, UnsetType] = unset,
        status: Union[SecurityAgentSituationalKnowledgeNonDeletedStatus, UnsetType] = unset,
        author_uuid: Union[List[str], UnsetType] = unset,
        knowledge_id: Union[List[str], UnsetType] = unset,
        expires_before: Union[datetime, UnsetType] = unset,
        expires_after: Union[datetime, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeListResponse:
        """List situational knowledge entries.

        List the organization's situational knowledge: short notes that Bits Security Analyst reads in the
        investigations they apply to. Entries are filtered, sorted, and paginated; ``meta.total_count`` is the size of
        the filtered set. Deleted entries are never returned.

        :param q: Keyword filter on title and content, at most 256 bytes. Matches partial words, reordered words, and small
            typos.
        :type q: str, optional
        :param status: Only return entries with this status. When omitted, returns entries of every status except ``deleted``.
        :type status: SecurityAgentSituationalKnowledgeNonDeletedStatus, optional
        :param author_uuid: Only return entries saved by one of these users. Repeat the parameter for several users, at most 100.
        :type author_uuid: [str], optional
        :param knowledge_id: Only return the entries with these IDs. Repeat the parameter for several entries, at most 100. IDs with no
            matching entry are left out.
        :type knowledge_id: [str], optional
        :param expires_before: Only return entries that expire strictly before this time. Entries that never expire are left out.
        :type expires_before: datetime, optional
        :param expires_after: Only return entries that expire at or after this time, and entries that never expire.
        :type expires_after: datetime, optional
        :param sort: Comma-separated sort keys; prefix a key with ``-`` for descending order, like ``status,-modified_at``. Allowed
            keys: ``modified_at`` , ``created_at`` , ``expiration_time`` , ``status`` , ``author_uuid`` , ``description``. Defaults to
            ``-modified_at``.
        :type sort: str, optional
        :param page_number: The 1-indexed page to return. Defaults to 1.
        :type page_number: int, optional
        :param page_size: The maximum number of entries per page. Defaults to 10; values above 50 are capped at 50.
        :type page_size: int, optional
        :rtype: SecurityAgentSituationalKnowledgeListResponse
        """
        kwargs: Dict[str, Any] = {}
        if q is not unset:
            kwargs["q"] = q

        if status is not unset:
            kwargs["status"] = status

        if author_uuid is not unset:
            kwargs["author_uuid"] = author_uuid

        if knowledge_id is not unset:
            kwargs["knowledge_id"] = knowledge_id

        if expires_before is not unset:
            kwargs["expires_before"] = expires_before

        if expires_after is not unset:
            kwargs["expires_after"] = expires_after

        if sort is not unset:
            kwargs["sort"] = sort

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def remove_security_agent_outreach_policy_domain(
        self,
        domain: str,
    ) -> SecurityAgentOutreachPolicyResponse:
        """Remove an allowed outreach domain.

        Remove one allowed email domain, by its name.

        :param domain: The allowed email domain to remove, for example ``example.com``. Case-insensitive.
        :type domain: str
        :rtype: SecurityAgentOutreachPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["domain"] = domain

        return self._remove_security_agent_outreach_policy_domain_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_outreach_mode(
        self,
        body: SecurityAgentOutreachModeUpdateRequest,
    ) -> SecurityAgentOutreachModeResponse:
        """Update the outreach mode.

        Set the organization's outreach mode: ``off`` (no user outreach), ``manual`` (outreach is only sent when an
        analyst triggers it), or ``automated`` (rules with outreach enabled auto-send automated interviews to users
        whose email domain is allowed).

        :param body: The new outreach mode.
        :type body: SecurityAgentOutreachModeUpdateRequest
        :rtype: SecurityAgentOutreachModeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_outreach_mode_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_outreach_policy_rules(
        self,
        body: SecurityAgentOutreachRulesUpdateRequest,
    ) -> SecurityAgentOutreachPolicyResponse:
        """Update outreach policy rules.

        Upsert the outreach automation state of detection rules. Each rule in the request gets the given state;
        rules not in the request keep their state. A rule with ``is_enabled: true`` auto-sends automated interviews
        in ``automated`` mode.

        :param body: The rules to upsert.
        :type body: SecurityAgentOutreachRulesUpdateRequest
        :rtype: SecurityAgentOutreachPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_outreach_policy_rules_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
        body: SecurityAgentSituationalKnowledgeRequest,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Update a situational knowledge entry.

        Replace a situational knowledge entry with the given fields. Each change increments ``version`` ; sending the
        current fields again changes nothing.

        To approve an entry Bits Security Analyst suggested (status ``pending_approval`` ), send the reviewed fields
        with ``approve: true`` , ``status: enabled`` , and the reviewed ``expected_version``. Editing a pending entry also
        requires ``expected_version``.

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :param body: The new fields of the entry.
        :type body: SecurityAgentSituationalKnowledgeRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        kwargs["body"] = body

        return self._update_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)
