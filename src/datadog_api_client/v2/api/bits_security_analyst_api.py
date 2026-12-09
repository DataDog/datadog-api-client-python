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
from datadog_api_client.v2.model.security_agent_global_knowledge_response import SecurityAgentGlobalKnowledgeResponse
from datadog_api_client.v2.model.security_agent_global_knowledge_update_request import (
    SecurityAgentGlobalKnowledgeUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_global_knowledge_versions_response import (
    SecurityAgentGlobalKnowledgeVersionsResponse,
)
from datadog_api_client.v2.model.security_agent_guidance_list_response import SecurityAgentGuidanceListResponse
from datadog_api_client.v2.model.security_agent_guidance_response import SecurityAgentGuidanceResponse
from datadog_api_client.v2.model.security_agent_guidance_create_request import SecurityAgentGuidanceCreateRequest
from datadog_api_client.v2.model.security_agent_guidance_update_request import SecurityAgentGuidanceUpdateRequest
from datadog_api_client.v2.model.security_agent_guidance_versions_response import SecurityAgentGuidanceVersionsResponse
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
from datadog_api_client.v2.model.security_agent_situational_knowledge_list_response import (
    SecurityAgentSituationalKnowledgeListResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_response import (
    SecurityAgentSituationalKnowledgeResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_request import (
    SecurityAgentSituationalKnowledgeCreateRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_update_request import (
    SecurityAgentSituationalKnowledgeUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_versions_response import (
    SecurityAgentSituationalKnowledgeVersionsResponse,
)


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

        self._create_security_agent_guidance_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGuidanceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance",
                "operation_id": "create_security_agent_guidance",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentGuidanceCreateRequest,),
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
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge",
                "operation_id": "create_security_agent_situational_knowledge",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentSituationalKnowledgeCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_agent_guidance_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance/{guidance_id}",
                "operation_id": "delete_security_agent_guidance",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "guidance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "guidance_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge/{knowledge_id}",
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
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_security_agent_global_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGlobalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/global_knowledge",
                "operation_id": "get_security_agent_global_knowledge",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_agent_guidance_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGuidanceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance/{guidance_id}",
                "operation_id": "get_security_agent_guidance",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "guidance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "guidance_id",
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

        self._get_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge/{knowledge_id}",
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

        self._list_security_agent_global_knowledge_versions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGlobalKnowledgeVersionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/global_knowledge/versions",
                "operation_id": "list_security_agent_global_knowledge_versions",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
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
                        "inclusive_maximum": 50,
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

        self._list_security_agent_guidance_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGuidanceListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance",
                "operation_id": "list_security_agent_guidance",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_tag": {
                    "openapi_types": (str,),
                    "attribute": "filter[tag]",
                    "location": "query",
                },
                "filter_query": {
                    "validation": {
                        "max_length": 256,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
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
                        "inclusive_maximum": 50,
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

        self._list_security_agent_guidance_versions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGuidanceVersionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance/{guidance_id}/versions",
                "operation_id": "list_security_agent_guidance_versions",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "guidance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "guidance_id",
                    "location": "path",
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
                        "inclusive_maximum": 50,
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
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge",
                "operation_id": "list_security_agent_situational_knowledge",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_tag": {
                    "openapi_types": (str,),
                    "attribute": "filter[tag]",
                    "location": "query",
                },
                "filter_query": {
                    "validation": {
                        "max_length": 256,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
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
                        "inclusive_maximum": 50,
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

        self._list_security_agent_situational_knowledge_versions_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeVersionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge/{knowledge_id}/versions",
                "operation_id": "list_security_agent_situational_knowledge_versions",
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
                        "inclusive_maximum": 50,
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

        self._update_security_agent_global_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGlobalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/global_knowledge",
                "operation_id": "update_security_agent_global_knowledge",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentGlobalKnowledgeUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_guidance_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentGuidanceResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/guidance/{guidance_id}",
                "operation_id": "update_security_agent_guidance",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "guidance_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "guidance_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentGuidanceUpdateRequest,),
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

        self._update_security_agent_situational_knowledge_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSituationalKnowledgeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/situational_knowledge/{knowledge_id}",
                "operation_id": "update_security_agent_situational_knowledge",
                "http_method": "PATCH",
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
                    "openapi_types": (SecurityAgentSituationalKnowledgeUpdateRequest,),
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

    def create_security_agent_guidance(
        self,
        body: SecurityAgentGuidanceCreateRequest,
    ) -> SecurityAgentGuidanceResponse:
        """Create guidance.

        Create a Bits Security Analyst guidance entry (playbook or standard operating procedure).
        ``content`` is capped at 30,000 Unicode characters, ``name`` is capped at 200 bytes and must be
        unique within the organization, and ``tags`` accepts at most 20 ``key:value`` or ``key:*`` scopes
        (60 bytes each), stored in lowercase. An organization can have at most 5 enabled unscoped (empty ``tags`` ) guidance entries;
        creating another returns ``409 Conflict``.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param body: Guidance entry to create.
        :type body: SecurityAgentGuidanceCreateRequest
        :rtype: SecurityAgentGuidanceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_guidance_endpoint.call_with_http_info(**kwargs)

    def create_security_agent_situational_knowledge(
        self,
        body: SecurityAgentSituationalKnowledgeCreateRequest,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Create situational knowledge.

        Create a situational knowledge entry for Bits Security Analyst.
        Length limits are measured in ``UTF-8`` bytes: ``content`` up to 1,000 bytes, ``title`` up to 200 bytes,
        at most 20 tags (60 bytes each), and ``applicable_datasource`` up to 100 bytes.
        Only ``enabled`` and ``disabled`` statuses are accepted on creation (defaults to ``enabled`` ).

        :param body: Situational knowledge entry to create.
        :type body: SecurityAgentSituationalKnowledgeCreateRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_guidance(
        self,
        guidance_id: str,
    ) -> None:
        """Delete guidance.

        Soft-delete a Bits Security Analyst guidance entry by ID.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param guidance_id: UUID of the guidance entry.
        :type guidance_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["guidance_id"] = guidance_id

        return self._delete_security_agent_guidance_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
    ) -> None:
        """Delete situational knowledge.

        Soft-delete a situational knowledge entry by ID.
        Works on ``enabled`` , ``disabled`` , and ``pending_approval`` entries (rejecting AI-suggested memories).

        :param knowledge_id: UUID of the situational knowledge entry.
        :type knowledge_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._delete_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_global_knowledge(
        self,
    ) -> SecurityAgentGlobalKnowledgeResponse:
        """Get global knowledge.

        Get the organization's global knowledge document for Bits Security Analyst.
        An organization that has never saved global knowledge returns an empty ``content`` string with ``version`` set to ``0``.

        :rtype: SecurityAgentGlobalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_security_agent_global_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_guidance(
        self,
        guidance_id: str,
    ) -> SecurityAgentGuidanceResponse:
        """Get guidance.

        Get a single Bits Security Analyst guidance entry by its ID.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param guidance_id: UUID of the guidance entry.
        :type guidance_id: str
        :rtype: SecurityAgentGuidanceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["guidance_id"] = guidance_id

        return self._get_security_agent_guidance_endpoint.call_with_http_info(**kwargs)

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

    def get_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Get situational knowledge.

        Get a single situational knowledge entry by its ID, including its current ``version`` and ``provenance``.
        If pending suggestions are not enabled for your organization, a ``pending_approval`` entry returns ``404 Not Found``.

        :param knowledge_id: UUID of the situational knowledge entry.
        :type knowledge_id: str
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._get_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_global_knowledge_versions(
        self,
        *,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentGlobalKnowledgeVersionsResponse:
        """List global knowledge versions.

        List the append-only version history of the organization's global knowledge document, ordered newest first.
        ``meta.page.total_filtered_count`` is the total number of saved versions across all pages.

        :param page_number: Zero-indexed page number.
        :type page_number: int, optional
        :param page_size: Number of versions to return per page (between 1 and 50).
        :type page_size: int, optional
        :rtype: SecurityAgentGlobalKnowledgeVersionsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_global_knowledge_versions_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_guidance(
        self,
        *,
        filter_status: Union[str, UnsetType] = unset,
        filter_tag: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentGuidanceListResponse:
        """List guidance.

        List Bits Security Analyst guidance entries (playbooks and standard operating procedures).
        Supports filtering by status, tag, and full-text query, with zero-indexed offset pagination.
        ``meta.page.total_filtered_count`` is the total number of matching guidance entries across all pages.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param filter_status: Filter guidance entries by status ( ``enabled`` or ``disabled`` ).
        :type filter_status: str, optional
        :param filter_tag: Filter guidance entries scoped to the specified signal tag ( ``key:value`` or ``key:*`` ).
        :type filter_tag: str, optional
        :param filter_query: Search query matched against guidance name and content (maximum 256 bytes).
        :type filter_query: str, optional
        :param page_number: Zero-indexed page number.
        :type page_number: int, optional
        :param page_size: Number of guidance entries per page (between 1 and 50).
        :type page_size: int, optional
        :rtype: SecurityAgentGuidanceListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_tag is not unset:
            kwargs["filter_tag"] = filter_tag

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_guidance_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_guidance_versions(
        self,
        guidance_id: str,
        *,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentGuidanceVersionsResponse:
        """List guidance versions.

        List the append-only version history of a Bits Security Analyst guidance entry, ordered newest first.
        ``meta.page.total_filtered_count`` is the total number of versions across all pages.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param guidance_id: UUID of the guidance entry.
        :type guidance_id: str
        :param page_number: Zero-indexed page number.
        :type page_number: int, optional
        :param page_size: Number of versions per page (between 1 and 50).
        :type page_size: int, optional
        :rtype: SecurityAgentGuidanceVersionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["guidance_id"] = guidance_id

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_guidance_versions_endpoint.call_with_http_info(**kwargs)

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
        filter_status: Union[str, UnsetType] = unset,
        filter_tag: Union[str, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeListResponse:
        """List situational knowledge.

        List situational knowledge entries and AI-suggested memories for Bits Security Analyst.
        Supports filtering by status, tag, and full-text query, with zero-indexed offset pagination.
        ``meta.page.total_filtered_count`` is the total number of matching entries across all pages.
        ``filter[tag]`` searches at most 1,000 entries and returns ``400 Bad Request`` when more would need to be searched;
        narrow the request with ``filter[query]`` or ``filter[status]``.
        If pending suggestions are not enabled for your organization, the list omits ``pending_approval`` entries and
        does not count them.

        :param filter_status: Filter entries by status ( ``enabled`` , ``disabled`` , or ``pending_approval`` ).
            Comma-separated values match any listed status.
        :type filter_status: str, optional
        :param filter_tag: Filter entries that include the specified tag. Searches at most 1,000 entries; a broader search returns ``400 Bad Request``.
        :type filter_tag: str, optional
        :param filter_query: Full-text search query across title and content (maximum 256 bytes).
        :type filter_query: str, optional
        :param page_number: Zero-indexed page number.
        :type page_number: int, optional
        :param page_size: Number of situational knowledge entries per page (between 1 and 50).
        :type page_size: int, optional
        :rtype: SecurityAgentSituationalKnowledgeListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_tag is not unset:
            kwargs["filter_tag"] = filter_tag

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_situational_knowledge_versions(
        self,
        knowledge_id: str,
        *,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeVersionsResponse:
        """List situational knowledge versions.

        List the append-only version history of a situational knowledge entry, ordered newest first.
        ``meta.page.total_filtered_count`` is the total number of versions across all pages.
        If pending suggestions are not enabled for your organization, a ``pending_approval`` entry returns ``404 Not Found``.

        :param knowledge_id: UUID of the situational knowledge entry.
        :type knowledge_id: str
        :param page_number: Zero-indexed page number.
        :type page_number: int, optional
        :param page_size: Number of versions per page (between 1 and 50).
        :type page_size: int, optional
        :rtype: SecurityAgentSituationalKnowledgeVersionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_situational_knowledge_versions_endpoint.call_with_http_info(**kwargs)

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

    def update_security_agent_global_knowledge(
        self,
        body: SecurityAgentGlobalKnowledgeUpdateRequest,
    ) -> SecurityAgentGlobalKnowledgeResponse:
        """Update global knowledge.

        Update the organization's global knowledge document for Bits Security Analyst by appending a new version.
        The ``content`` field is capped at 10,000 bytes ( ``UTF-8`` byte length). Passing an empty string clears the document.

        :param body: The new global knowledge content.
        :type body: SecurityAgentGlobalKnowledgeUpdateRequest
        :rtype: SecurityAgentGlobalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_global_knowledge_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_guidance(
        self,
        guidance_id: str,
        body: SecurityAgentGuidanceUpdateRequest,
    ) -> SecurityAgentGuidanceResponse:
        """Update guidance.

        Update an existing Bits Security Analyst guidance entry by appending a new version.
        Provide ``expected_version`` for optimistic concurrency control; a mismatch returns ``409 Conflict``.

        **Note** : Bits Security Analyst uses guidance entries during investigations only when playbooks are enabled
        for your organization. To enable playbooks, contact `Datadog support <https://docs.datadoghq.com/help/>`_.

        :param guidance_id: UUID of the guidance entry.
        :type guidance_id: str
        :param body: Fields to update on the guidance entry.
        :type body: SecurityAgentGuidanceUpdateRequest
        :rtype: SecurityAgentGuidanceResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["guidance_id"] = guidance_id

        kwargs["body"] = body

        return self._update_security_agent_guidance_endpoint.call_with_http_info(**kwargs)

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
        body: SecurityAgentSituationalKnowledgeUpdateRequest,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Update situational knowledge.

        Update an existing situational knowledge entry by appending a new version.
        Setting ``status`` to ``enabled`` on a ``pending_approval`` entry approves the AI-suggested memory; approving
        requires ``expected_version`` , and an approval without it returns ``400 Bad Request``.
        Provide ``expected_version`` for optimistic concurrency control; a mismatch returns ``409 Conflict``.
        Omitted fields are left unchanged. Pass ``null`` for ``expires_at`` or ``applicable_datasource`` to clear it.
        If pending suggestions are not enabled for your organization, a ``pending_approval`` entry returns ``404 Not Found``.

        :param knowledge_id: UUID of the situational knowledge entry.
        :type knowledge_id: str
        :param body: Fields to update on the situational knowledge entry.
        :type body: SecurityAgentSituationalKnowledgeUpdateRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        kwargs["body"] = body

        return self._update_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)
