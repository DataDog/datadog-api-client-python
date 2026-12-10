# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, List, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.security_agent_action_connection_list_response import (
    SecurityAgentActionConnectionListResponse,
)
from datadog_api_client.v2.model.security_agent_action_connection_response import SecurityAgentActionConnectionResponse
from datadog_api_client.v2.model.security_agent_action_connection_update_request import (
    SecurityAgentActionConnectionUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_investigations_list_response import (
    SecurityAgentInvestigationsListResponse,
)
from datadog_api_client.v2.model.security_agent_investigation_counts_response import (
    SecurityAgentInvestigationCountsResponse,
)
from datadog_api_client.v2.model.security_agent_investigation_count_field import SecurityAgentInvestigationCountField
from datadog_api_client.v2.model.security_agent_investigation_response import SecurityAgentInvestigationResponse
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
from datadog_api_client.v2.model.security_agent_rule_activation_list_response import (
    SecurityAgentRuleActivationListResponse,
)
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_response import (
    SecurityAgentRuleActivationsBulkUpdateResponse,
)
from datadog_api_client.v2.model.security_agent_rule_activations_bulk_update_request import (
    SecurityAgentRuleActivationsBulkUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_rule_activation_response import SecurityAgentRuleActivationResponse
from datadog_api_client.v2.model.security_agent_rule_activation_update_request import (
    SecurityAgentRuleActivationUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_settings_response import SecurityAgentSettingsResponse
from datadog_api_client.v2.model.security_agent_settings_update_request import SecurityAgentSettingsUpdateRequest


class BitsSecurityAnalystApi:
    """
    Use the Bits Security Analyst endpoints to find the investigations of your Cloud SIEM signals, read an
    investigation's verdict and findings, count investigations, and manage organization context, guidance, and
    analyst configuration.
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

        self._delete_security_agent_action_connection_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/action_connections/{source_id}",
                "operation_id": "delete_security_agent_action_connection",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "source_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_agent_rule_activation_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/rule_activations/{rule_id}",
                "operation_id": "delete_security_agent_rule_activation",
                "http_method": "DELETE",
                "version": "v2",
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

        self._get_security_agent_action_connection_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentActionConnectionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/action_connections/{source_id}",
                "operation_id": "get_security_agent_action_connection",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "source_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source_id",
                    "location": "path",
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

        self._get_security_agent_rule_activation_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentRuleActivationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/rule_activations/{rule_id}",
                "operation_id": "get_security_agent_rule_activation",
                "http_method": "GET",
                "version": "v2",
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

        self._get_security_agent_settings_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSettingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/settings",
                "operation_id": "get_security_agent_settings",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_agent_action_connections_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentActionConnectionListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/action_connections",
                "operation_id": "list_security_agent_action_connections",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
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

        self._list_security_agent_rule_activations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentRuleActivationListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/rule_activations",
                "operation_id": "list_security_agent_rule_activations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_compatible": {
                    "openapi_types": (bool,),
                    "attribute": "filter[compatible]",
                    "location": "query",
                },
                "filter_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[enabled]",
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

        self._update_security_agent_action_connection_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentActionConnectionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/action_connections/{source_id}",
                "operation_id": "update_security_agent_action_connection",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "source_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentActionConnectionUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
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

        self._update_security_agent_rule_activation_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentRuleActivationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/rule_activations/{rule_id}",
                "operation_id": "update_security_agent_rule_activation",
                "http_method": "PUT",
                "version": "v2",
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
                    "openapi_types": (SecurityAgentRuleActivationUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_rule_activations_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentRuleActivationsBulkUpdateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/rule_activations",
                "operation_id": "update_security_agent_rule_activations",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentRuleActivationsBulkUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_settings_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSettingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/settings",
                "operation_id": "update_security_agent_settings",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentSettingsUpdateRequest,),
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

    def delete_security_agent_action_connection(
        self,
        source_id: str,
    ) -> None:
        """Delete an action connection binding.

        Remove the Workflow Automation action connection binding for an external source in Bits Security Analyst.

        :param source_id: The external source identifier (for example, ``urlscan`` , ``sentinelone`` , or ``crowdstrike`` ).
        :type source_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source_id"] = source_id

        return self._delete_security_agent_action_connection_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_rule_activation(
        self,
        rule_id: str,
    ) -> None:
        """Deactivate a detection rule.

        Disable Bits Security Analyst investigations for a single Cloud SIEM detection rule. This endpoint skips
        compatibility checks so deprecated or deleted detection rules can always be cleanly deactivated.

        :param rule_id: The Cloud SIEM detection rule ID.
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_agent_rule_activation_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_action_connection(
        self,
        source_id: str,
    ) -> SecurityAgentActionConnectionResponse:
        """Get an action connection binding.

        Get the Workflow Automation action connection binding configured for a specific external source in Bits
        Security Analyst.

        :param source_id: The external source identifier (for example, ``urlscan`` , ``sentinelone`` , or ``crowdstrike`` ).
        :type source_id: str
        :rtype: SecurityAgentActionConnectionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source_id"] = source_id

        return self._get_security_agent_action_connection_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_investigation(
        self,
        investigation_id: str,
        *,
        fields_investigations: Union[List[SecurityAgentInvestigationField], UnsetType] = unset,
    ) -> SecurityAgentInvestigationResponse:
        """Get a Bits Security Analyst investigation.

        Get a Bits Security Analyst investigation by its ID, with its verdict, conclusion, evidence, steps, and
        response suggestions. While the investigation is running, the response has a ``Retry-After`` header.

        :param investigation_id: The ID of the investigation, as returned by the list.
        :type investigation_id: str
        :param fields_investigations: Attributes to return, comma-separated. Defaults to all attributes.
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

    def get_security_agent_rule_activation(
        self,
        rule_id: str,
    ) -> SecurityAgentRuleActivationResponse:
        """Get a detection rule activation.

        Get the Bits Security Analyst activation status and compatibility metadata for a single Cloud SIEM detection
        rule.

        :param rule_id: The Cloud SIEM detection rule ID.
        :type rule_id: str
        :rtype: SecurityAgentRuleActivationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_agent_rule_activation_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_settings(
        self,
    ) -> SecurityAgentSettingsResponse:
        """Get Bits Security Analyst settings.

        Get the organization's Bits Security Analyst configuration settings, including activation state, minimum signal
        severity, filter query, signal grouping settings, rule tuning thresholds, and standalone mode.

        Organizations that have not saved custom settings return ``200 OK`` with the default values.

        :rtype: SecurityAgentSettingsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_security_agent_settings_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_action_connections(
        self,
    ) -> SecurityAgentActionConnectionListResponse:
        """List action connection bindings.

        List all external tool action connection bindings configured for Bits Security Analyst in the organization.
        Each binding maps a supported external source identifier to a Workflow Automation action connection UUID.

        :rtype: SecurityAgentActionConnectionListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_agent_action_connections_endpoint.call_with_http_info(**kwargs)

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

    def list_security_agent_rule_activations(
        self,
        *,
        filter_compatible: Union[bool, UnsetType] = unset,
        filter_enabled: Union[bool, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentRuleActivationListResponse:
        """List detection rule activations.

        List Cloud SIEM detection rule activation states for Bits Security Analyst with optional compatibility and
        enabled filters and offset pagination.

        :param filter_compatible: Filter detection rules by whether they are compatible with Bits Security Analyst.
        :type filter_compatible: bool, optional
        :param filter_enabled: Filter detection rules by whether Bits Security Analyst investigation is enabled.
        :type filter_enabled: bool, optional
        :param page_number: Zero-indexed page number to return.
        :type page_number: int, optional
        :param page_size: Number of rule activations per page ( ``1`` to ``100`` ).
        :type page_size: int, optional
        :rtype: SecurityAgentRuleActivationListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_compatible is not unset:
            kwargs["filter_compatible"] = filter_compatible

        if filter_enabled is not unset:
            kwargs["filter_enabled"] = filter_enabled

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_rule_activations_endpoint.call_with_http_info(**kwargs)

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

    def update_security_agent_action_connection(
        self,
        source_id: str,
        body: SecurityAgentActionConnectionUpdateRequest,
    ) -> SecurityAgentActionConnectionResponse:
        """Set an action connection binding.

        Bind a Workflow Automation action connection UUID to an external source for Bits Security Analyst. Only
        supported external source identifiers are accepted. Sensitive integrations (such as ``sentinelone`` and
        ``crowdstrike`` ) must be enabled for your organization, and return ``403 Forbidden`` otherwise. To enable them,
        contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param source_id: The external source identifier (for example, ``urlscan`` , ``sentinelone`` , or ``crowdstrike`` ).
        :type source_id: str
        :param body: Action connection binding attributes.
        :type body: SecurityAgentActionConnectionUpdateRequest
        :rtype: SecurityAgentActionConnectionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source_id"] = source_id

        kwargs["body"] = body

        return self._update_security_agent_action_connection_endpoint.call_with_http_info(**kwargs)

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

    def update_security_agent_rule_activation(
        self,
        rule_id: str,
        body: SecurityAgentRuleActivationUpdateRequest,
    ) -> SecurityAgentRuleActivationResponse:
        """Set a detection rule activation.

        Enable or disable Bits Security Analyst investigations for a single Cloud SIEM detection rule. Enabling a rule
        requires the rule to be compatible with Bits Security Analyst.

        :param rule_id: The Cloud SIEM detection rule ID.
        :type rule_id: str
        :param body: Activation state for the detection rule.
        :type body: SecurityAgentRuleActivationUpdateRequest
        :rtype: SecurityAgentRuleActivationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_agent_rule_activation_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_rule_activations(
        self,
        body: SecurityAgentRuleActivationsBulkUpdateRequest,
    ) -> SecurityAgentRuleActivationsBulkUpdateResponse:
        """Bulk update detection rule activations.

        Enable or disable Bits Security Analyst investigations for multiple Cloud SIEM detection rules in a single
        request.

        :param body: List of rule activation updates to apply.
        :type body: SecurityAgentRuleActivationsBulkUpdateRequest
        :rtype: SecurityAgentRuleActivationsBulkUpdateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_rule_activations_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_settings(
        self,
        body: SecurityAgentSettingsUpdateRequest,
    ) -> SecurityAgentSettingsResponse:
        """Update Bits Security Analyst settings.

        Partially update the organization's Bits Security Analyst configuration settings. Omitted fields remain
        unchanged.

        Setting ``activated: true`` through this API enables investigations without automatically activating
        compatible detection rules. Setting ``activated: false`` pauses investigations non-destructively while
        preserving active rules, ``filter_query`` , and ``min_severity`` (unlike the deactivate toggle in the Datadog app,
        which resets configuration).

        Updating ``grouping_settings`` requires signal grouping to be enabled for your organization, and returns
        ``403 Forbidden`` otherwise. To enable it, contact `Datadog support <https://docs.datadoghq.com/help/>`_.
        Each strategy ID is verified against Cloud SIEM.

        :param body: Settings attributes to update.
        :type body: SecurityAgentSettingsUpdateRequest
        :rtype: SecurityAgentSettingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_settings_endpoint.call_with_http_info(**kwargs)
