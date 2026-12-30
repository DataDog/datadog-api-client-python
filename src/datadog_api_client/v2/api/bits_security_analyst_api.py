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
from datadog_api_client.v2.model.security_agent_global_knowledge_response import SecurityAgentGlobalKnowledgeResponse
from datadog_api_client.v2.model.security_agent_global_knowledge_update_request import (
    SecurityAgentGlobalKnowledgeUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_integration_connection_list_response import (
    SecurityAgentIntegrationConnectionListResponse,
)
from datadog_api_client.v2.model.security_agent_integration_connection_response import (
    SecurityAgentIntegrationConnectionResponse,
)
from datadog_api_client.v2.model.security_agent_integration_connection_update_request import (
    SecurityAgentIntegrationConnectionUpdateRequest,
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
from datadog_api_client.v2.model.security_agent_situational_knowledge_list_response import (
    SecurityAgentSituationalKnowledgeListResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_status import (
    SecurityAgentSituationalKnowledgeStatus,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_sort import SecurityAgentSituationalKnowledgeSort
from datadog_api_client.v2.model.security_agent_situational_knowledge_response import (
    SecurityAgentSituationalKnowledgeResponse,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_create_request import (
    SecurityAgentSituationalKnowledgeCreateRequest,
)
from datadog_api_client.v2.model.security_agent_situational_knowledge_update_request import (
    SecurityAgentSituationalKnowledgeUpdateRequest,
)
from datadog_api_client.v2.model.security_agent_skill_list_response import SecurityAgentSkillListResponse
from datadog_api_client.v2.model.security_agent_skill_status import SecurityAgentSkillStatus
from datadog_api_client.v2.model.security_agent_skill_response import SecurityAgentSkillResponse
from datadog_api_client.v2.model.security_agent_skill_create_request import SecurityAgentSkillCreateRequest
from datadog_api_client.v2.model.security_agent_skill_update_request import SecurityAgentSkillUpdateRequest


class BitsSecurityAnalystApi:
    """
    Use the Bits Security Analyst endpoints to start investigations of your Cloud SIEM signals, find their
    investigations, read an investigation's verdict and findings, and count investigations. Manage the
    organization context Bits Security Analyst reads in every investigation.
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

        self._create_security_agent_skill_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSkillResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/skills",
                "operation_id": "create_security_agent_skill",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentSkillCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_agent_integration_connection_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/integration_connections/{source}",
                "operation_id": "delete_security_agent_integration_connection",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "source": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source",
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

        self._delete_security_agent_skill_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/skills/{knowledge_id}",
                "operation_id": "delete_security_agent_skill",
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

        self._get_security_agent_integration_connection_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentIntegrationConnectionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/integration_connections/{source}",
                "operation_id": "get_security_agent_integration_connection",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "source": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source",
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

        self._get_security_agent_skill_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSkillResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/skills/{knowledge_id}",
                "operation_id": "get_security_agent_skill",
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

        self._list_security_agent_integration_connections_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentIntegrationConnectionListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/integration_connections",
                "operation_id": "list_security_agent_integration_connections",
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
                "filter_query": {
                    "validation": {
                        "max_length": 256,
                        "min_length": 1,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (SecurityAgentSituationalKnowledgeStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_id": {
                    "validation": {
                        "max_items": 100,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[id]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_author_uuid": {
                    "validation": {
                        "max_items": 100,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[author_uuid]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "filter_expires_before": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[expires_before]",
                    "location": "query",
                },
                "filter_expires_after": {
                    "openapi_types": (datetime,),
                    "attribute": "filter[expires_after]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityAgentSituationalKnowledgeSort,),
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

        self._list_security_agent_skills_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSkillListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/skills",
                "operation_id": "list_security_agent_skills",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_status": {
                    "openapi_types": (SecurityAgentSkillStatus,),
                    "attribute": "filter[status]",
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
                "http_method": "PUT",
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

        self._update_security_agent_integration_connection_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentIntegrationConnectionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/integration_connections/{source}",
                "operation_id": "update_security_agent_integration_connection",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "source": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "source",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SecurityAgentIntegrationConnectionUpdateRequest,),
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
                    "openapi_types": (SecurityAgentSituationalKnowledgeUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_agent_skill_endpoint = _Endpoint(
            settings={
                "response_type": (SecurityAgentSkillResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/security_agent/skills/{knowledge_id}",
                "operation_id": "update_security_agent_skill",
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
                    "openapi_types": (SecurityAgentSkillUpdateRequest,),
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
        body: SecurityAgentSituationalKnowledgeCreateRequest,
    ) -> SecurityAgentSituationalKnowledgeResponse:
        """Create a situational knowledge entry.

        Create a situational knowledge entry (a context entry, shown as Situational Context in Datadog).

        :param body: The entry to create.
        :type body: SecurityAgentSituationalKnowledgeCreateRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def create_security_agent_skill(
        self,
        body: SecurityAgentSkillCreateRequest,
    ) -> SecurityAgentSkillResponse:
        """Create a skill.

        Create a skill (also called a playbook).

        :param body: The skill to create.
        :type body: SecurityAgentSkillCreateRequest
        :rtype: SecurityAgentSkillResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_agent_skill_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_integration_connection(
        self,
        source: str,
    ) -> None:
        """Delete an integration connection.

        Stop using a connection for an external tool. The connection itself is not deleted. If you can edit it and no
        other tool uses it, Bits Security Analyst also loses its access to it. Bits Security Analyst no longer investigates
        the signals of a tool that needs a connection for investigations, such as CrowdStrike or SentinelOne.

        :param source: The external tool. You can set a connection for ``aws`` , ``azure`` , ``cloudflare`` , ``crowdstrike`` , ``gcp`` , ``github`` ,
            ``gitlab`` , ``googleworkspace`` , ``kubernetes`` , ``okta`` , and ``sentinelone``.
        :type source: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source"] = source

        return self._delete_security_agent_integration_connection_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_situational_knowledge(
        self,
        knowledge_id: str,
    ) -> None:
        """Delete a situational knowledge entry.

        Delete a situational knowledge entry (a context entry, shown as Situational Context in Datadog).

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._delete_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def delete_security_agent_skill(
        self,
        knowledge_id: str,
    ) -> None:
        """Delete a skill.

        Delete a skill (also called a playbook).

        :param knowledge_id: The ID of the skill.
        :type knowledge_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._delete_security_agent_skill_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_global_knowledge(
        self,
    ) -> SecurityAgentGlobalKnowledgeResponse:
        """Get the global knowledge.

        Get the organization's global knowledge, shown as General Org Context in Datadog: one free-text document that
        Bits Security Analyst reads in every investigation.

        :rtype: SecurityAgentGlobalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._get_security_agent_global_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_integration_connection(
        self,
        source: str,
    ) -> SecurityAgentIntegrationConnectionResponse:
        """Get an integration connection.

        Get the Action Platform connection that Bits Security Analyst uses for an external tool.

        :param source: The external tool. You can set a connection for ``aws`` , ``azure`` , ``cloudflare`` , ``crowdstrike`` , ``gcp`` , ``github`` ,
            ``gitlab`` , ``googleworkspace`` , ``kubernetes`` , ``okta`` , and ``sentinelone``.
        :type source: str
        :rtype: SecurityAgentIntegrationConnectionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source"] = source

        return self._get_security_agent_integration_connection_endpoint.call_with_http_info(**kwargs)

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

        Get a situational knowledge entry (a context entry, shown as Situational Context in Datadog) by its ID.

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._get_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def get_security_agent_skill(
        self,
        knowledge_id: str,
    ) -> SecurityAgentSkillResponse:
        """Get a skill.

        Get a skill (also called a playbook) by its ID.

        :param knowledge_id: The ID of the skill.
        :type knowledge_id: str
        :rtype: SecurityAgentSkillResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        return self._get_security_agent_skill_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_integration_connections(
        self,
    ) -> SecurityAgentIntegrationConnectionListResponse:
        """List integration connections.

        List the Action Platform connection that Bits Security Analyst uses for each external tool. A tool with no
        connection is not in the list.

        :rtype: SecurityAgentIntegrationConnectionListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_agent_integration_connections_endpoint.call_with_http_info(**kwargs)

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
        filter_query: Union[str, UnsetType] = unset,
        filter_status: Union[SecurityAgentSituationalKnowledgeStatus, UnsetType] = unset,
        filter_id: Union[List[str], UnsetType] = unset,
        filter_author_uuid: Union[List[str], UnsetType] = unset,
        filter_expires_before: Union[datetime, UnsetType] = unset,
        filter_expires_after: Union[datetime, UnsetType] = unset,
        sort: Union[SecurityAgentSituationalKnowledgeSort, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSituationalKnowledgeListResponse:
        """List situational knowledge.

        List the organization's situational knowledge (context entries, shown as Situational Context in Datadog):
        short notes Bits Security Analyst reads when they apply to an investigation.

        :param filter_query: Keyword filter on title and content, at most 256 characters. An empty value returns ``400``. A whitespace-only
            value is read as no keyword filter.
        :type filter_query: str, optional
        :param filter_status: Only return entries with this status.
        :type filter_status: SecurityAgentSituationalKnowledgeStatus, optional
        :param filter_id: Only return the entries with these IDs. Repeat the parameter for several entries, at most 100. An empty value returns ``400``.
        :type filter_id: [str], optional
        :param filter_author_uuid: Only return entries whose current version was saved by one of these users. Repeat the parameter for several users, at most 100. An empty value returns ``400``.
        :type filter_author_uuid: [str], optional
        :param filter_expires_before: Only return entries that expire before this time. Entries that never expire are left out.
        :type filter_expires_before: datetime, optional
        :param filter_expires_after: Only return entries that expire at or after this time, and entries that never expire.
        :type filter_expires_after: datetime, optional
        :param sort: Sort field, prefixed with ``-`` for descending. ``title`` sorts by title, or by content for entries without a
            title.
        :type sort: SecurityAgentSituationalKnowledgeSort, optional
        :param page_number: Page number, starting at 1.
        :type page_number: int, optional
        :param page_size: Number of entries per page, at most 50. Larger values return ``400``.
        :type page_size: int, optional
        :rtype: SecurityAgentSituationalKnowledgeListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_author_uuid is not unset:
            kwargs["filter_author_uuid"] = filter_author_uuid

        if filter_expires_before is not unset:
            kwargs["filter_expires_before"] = filter_expires_before

        if filter_expires_after is not unset:
            kwargs["filter_expires_after"] = filter_expires_after

        if sort is not unset:
            kwargs["sort"] = sort

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def list_security_agent_skills(
        self,
        *,
        filter_status: Union[SecurityAgentSkillStatus, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> SecurityAgentSkillListResponse:
        """List skills.

        List the organization's skills: step-by-step guidance, also called playbooks, that Bits
        Security Analyst follows in the investigations their tags match.

        :param filter_status: Only return skills with this status.
        :type filter_status: SecurityAgentSkillStatus, optional
        :param page_number: Page number, starting at 1.
        :type page_number: int, optional
        :param page_size: Number of skills per page, at most 50. Larger values return ``400``.
        :type page_size: int, optional
        :rtype: SecurityAgentSkillListResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._list_security_agent_skills_endpoint.call_with_http_info(**kwargs)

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
        """Update the global knowledge.

        Replace the whole global knowledge document, shown as General Org Context in Datadog. To change part of it,
        get it first and send the full new text.

        :param body: The new global knowledge.
        :type body: SecurityAgentGlobalKnowledgeUpdateRequest
        :rtype: SecurityAgentGlobalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_security_agent_global_knowledge_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_integration_connection(
        self,
        source: str,
        body: SecurityAgentIntegrationConnectionUpdateRequest,
    ) -> SecurityAgentIntegrationConnectionResponse:
        """Set an integration connection.

        Set the Action Platform connection that Bits Security Analyst uses for an external tool. This replaces the tool's
        current connection, if it has one.

        If access to the connection is restricted, this also gives Bits Security Analyst the ``resolver`` relation in the
        connection's restriction policy. It removes that relation from the previous connection when no other tool uses it
        and you can edit that connection. If you manage the policy elsewhere, such as in Terraform, keep the ``resolver``
        relation in it: without it, Bits Security Analyst cannot use the connection.

        An application key with scopes also needs ``connections_read`` and ``connections_write``.

        :param source: The external tool. You can set a connection for ``aws`` , ``azure`` , ``cloudflare`` , ``crowdstrike`` , ``gcp`` , ``github`` ,
            ``gitlab`` , ``googleworkspace`` , ``kubernetes`` , ``okta`` , and ``sentinelone``.
        :type source: str
        :param body: The connection to use.
        :type body: SecurityAgentIntegrationConnectionUpdateRequest
        :rtype: SecurityAgentIntegrationConnectionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["source"] = source

        kwargs["body"] = body

        return self._update_security_agent_integration_connection_endpoint.call_with_http_info(**kwargs)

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
        """Update a situational knowledge entry.

        Replace a situational knowledge entry (a context entry, shown as Situational Context in Datadog). The request
        replaces the whole entry: send ``content`` , ``status`` , and the optional attributes to keep, and omit the ones
        that are unset or that you want to clear. The entry keeps its ID and gets a new version.

        :param knowledge_id: The ID of the situational knowledge entry.
        :type knowledge_id: str
        :param body: The new entry.
        :type body: SecurityAgentSituationalKnowledgeUpdateRequest
        :rtype: SecurityAgentSituationalKnowledgeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        kwargs["body"] = body

        return self._update_security_agent_situational_knowledge_endpoint.call_with_http_info(**kwargs)

    def update_security_agent_skill(
        self,
        knowledge_id: str,
        body: SecurityAgentSkillUpdateRequest,
    ) -> SecurityAgentSkillResponse:
        """Update a skill.

        Replace a skill (also called a playbook). The request replaces the whole skill: send ``name`` ,
        ``content`` , ``status`` , and the tags to keep, and omit ``tags`` to clear them. The skill keeps its ID and gets
        a new version.

        :param knowledge_id: The ID of the skill.
        :type knowledge_id: str
        :param body: The new skill.
        :type body: SecurityAgentSkillUpdateRequest
        :rtype: SecurityAgentSkillResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["knowledge_id"] = knowledge_id

        kwargs["body"] = body

        return self._update_security_agent_skill_endpoint.call_with_http_info(**kwargs)
