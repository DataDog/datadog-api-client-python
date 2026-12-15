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
    file_type,
    UnsetType,
    unset,
)
from datadog_api_client_code_security.v2.model.sca_request import ScaRequest
from datadog_api_client_code_security.v2.model.mcp_scan_request_response import McpScanRequestResponse
from datadog_api_client_code_security.v2.model.mcp_scan_request import McpScanRequest
from datadog_api_client_code_security.v2.model.scan_result_response import ScanResultResponse
from datadog_api_client_code_security.v2.model.licenses_list_response import LicensesListResponse
from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_response import (
    ResolveVulnerableSymbolsResponse,
)
from datadog_api_client_code_security.v2.model.resolve_vulnerable_symbols_request import ResolveVulnerableSymbolsRequest
from datadog_api_client_code_security.v2.model.ai_memory_violation_results_response import (
    AiMemoryViolationResultsResponse,
)
from datadog_api_client_code_security.v2.model.ai_memory_violation_result_request import AiMemoryViolationResultRequest
from datadog_api_client_code_security.v2.model.ai_prompts_response import AiPromptsResponse
from datadog_api_client_code_security.v2.model.ai_custom_rulesets_response import AiCustomRulesetsResponse
from datadog_api_client_code_security.v2.model.ai_custom_ruleset_response import AiCustomRulesetResponse
from datadog_api_client_code_security.v2.model.ai_custom_ruleset_request import AiCustomRulesetRequest
from datadog_api_client_code_security.v2.model.ai_custom_ruleset_update_request import AiCustomRulesetUpdateRequest
from datadog_api_client_code_security.v2.model.ai_custom_rule_response import AiCustomRuleResponse
from datadog_api_client_code_security.v2.model.ai_custom_rule_request import AiCustomRuleRequest
from datadog_api_client_code_security.v2.model.ai_custom_rule_revisions_response import AiCustomRuleRevisionsResponse
from datadog_api_client_code_security.v2.model.ai_custom_rule_revision_response_data import (
    AiCustomRuleRevisionResponseData,
)
from datadog_api_client_code_security.v2.model.ai_custom_rule_revision_request import AiCustomRuleRevisionRequest
from datadog_api_client_code_security.v2.model.ai_custom_rule_revision_response import AiCustomRuleRevisionResponse
from datadog_api_client_code_security.v2.model.sast_rulesets_response import SastRulesetsResponse
from datadog_api_client_code_security.v2.model.custom_ruleset_list_response import CustomRulesetListResponse
from datadog_api_client_code_security.v2.model.custom_ruleset_response import CustomRulesetResponse
from datadog_api_client_code_security.v2.model.custom_ruleset_request import CustomRulesetRequest
from datadog_api_client_code_security.v2.model.custom_rule_response import CustomRuleResponse
from datadog_api_client_code_security.v2.model.custom_rule_request import CustomRuleRequest
from datadog_api_client_code_security.v2.model.custom_rule_revisions_response import CustomRuleRevisionsResponse
from datadog_api_client_code_security.v2.model.custom_rule_revision import CustomRuleRevision
from datadog_api_client_code_security.v2.model.custom_rule_revision_request import CustomRuleRevisionRequest
from datadog_api_client_code_security.v2.model.revert_custom_rule_revision_request import (
    RevertCustomRuleRevisionRequest,
)
from datadog_api_client_code_security.v2.model.custom_rule_revision_response import CustomRuleRevisionResponse
from datadog_api_client_code_security.v2.model.default_rulesets_per_language_response import (
    DefaultRulesetsPerLanguageResponse,
)
from datadog_api_client_code_security.v2.model.get_multiple_rulesets_response import GetMultipleRulesetsResponse
from datadog_api_client_code_security.v2.model.get_multiple_rulesets_request import GetMultipleRulesetsRequest
from datadog_api_client_code_security.v2.model.sast_ruleset_response import SastRulesetResponse
from datadog_api_client_code_security.v2.model.secret_rule_array import SecretRuleArray
from datadog_api_client_code_security.v2.model.analysis_response import AnalysisResponse
from datadog_api_client_code_security.v2.model.analysis_request import AnalysisRequest
from datadog_api_client_code_security.v2.model.get_ast_response import GetAstResponse
from datadog_api_client_code_security.v2.model.get_ast_request import GetAstRequest
from datadog_api_client_code_security.v2.model.node_types_response import NodeTypesResponse
from datadog_api_client_code_security.version import __version__

_USER_AGENT = package_user_agent("code-security", __version__)


class StaticAnalysisApi:
    """
    API for static analysis
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_ai_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules",
                "operation_id": "create_ai_custom_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AiCustomRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_ai_custom_rule_revision_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules/{rule_name}/revisions",
                "operation_id": "create_ai_custom_rule_revision",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AiCustomRuleRevisionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_ai_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets",
                "operation_id": "create_ai_custom_ruleset",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AiCustomRulesetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_ai_memory_violation_result_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/memory",
                "operation_id": "create_ai_memory_violation_result",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AiMemoryViolationResultRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules",
                "operation_id": "create_custom_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CustomRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_custom_rule_revision_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}/revisions",
                "operation_id": "create_custom_rule_revision",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CustomRuleRevisionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets",
                "operation_id": "create_custom_ruleset",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CustomRulesetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_sca_resolve_vulnerable_symbols_endpoint = _Endpoint(
            settings={
                "response_type": (ResolveVulnerableSymbolsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis-sca/vulnerabilities/resolve-vulnerable-symbols",
                "operation_id": "create_sca_resolve_vulnerable_symbols",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ResolveVulnerableSymbolsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_sca_result_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis-sca/dependencies",
                "operation_id": "create_sca_result",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (ScaRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_sca_scan_endpoint = _Endpoint(
            settings={
                "response_type": (McpScanRequestResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis-sca/dependencies/scan",
                "operation_id": "create_sca_scan",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (McpScanRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_static_analysis_ast_endpoint = _Endpoint(
            settings={
                "response_type": (GetAstResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/get-ast",
                "operation_id": "create_static_analysis_ast",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GetAstRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_static_analysis_server_analysis_endpoint = _Endpoint(
            settings={
                "response_type": (AnalysisResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/analyze",
                "operation_id": "create_static_analysis_server_analysis",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AnalysisRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_ai_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules/{rule_name}",
                "operation_id": "delete_ai_custom_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_ai_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}",
                "operation_id": "delete_ai_custom_ruleset",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_ai_memory_violation_result_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/memory/{id}",
                "operation_id": "delete_ai_memory_violation_result",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}",
                "operation_id": "delete_custom_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}",
                "operation_id": "delete_custom_ruleset",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_ai_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules/{rule_name}",
                "operation_id": "get_ai_custom_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_ai_custom_rule_revision_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRuleRevisionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules/{rule_name}/revisions/{id}",
                "operation_id": "get_ai_custom_rule_revision",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_ai_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}",
                "operation_id": "get_ai_custom_ruleset",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}",
                "operation_id": "get_custom_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_rule_revision_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRuleRevisionResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}/revisions/{id}",
                "operation_id": "get_custom_rule_revision",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}",
                "operation_id": "get_custom_ruleset",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_sca_scan_endpoint = _Endpoint(
            settings={
                "response_type": (ScanResultResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis-sca/dependencies/scan/{job_id}",
                "operation_id": "get_sca_scan",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "job_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "job_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_secrets_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SecretRuleArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/secrets/rules",
                "operation_id": "get_secrets_rules",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_default_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultRulesetsPerLanguageResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/default-rulesets/{language}",
                "operation_id": "get_static_analysis_default_rulesets",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "language": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "language",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_node_types_endpoint = _Endpoint(
            settings={
                "response_type": (NodeTypesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/node-types/{language}",
                "operation_id": "get_static_analysis_node_types",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "language": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "language",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (SastRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/rulesets/{ruleset_name}",
                "operation_id": "get_static_analysis_ruleset",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "include_tests": {
                    "openapi_types": (bool,),
                    "attribute": "include_tests",
                    "location": "query",
                },
                "include_testing_rules": {
                    "openapi_types": (bool,),
                    "attribute": "include_testing_rules",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_static_analysis_tree_sitter_wasm_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/static-analysis-server/tree-sitter-wasm/{file}",
                "operation_id": "get_static_analysis_tree_sitter_wasm",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "file": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "file",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/octet-stream", "application/json"],
            },
            api_client=api_client,
        )

        self._list_ai_custom_rule_revisions_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRuleRevisionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}/rules/{rule_name}/revisions",
                "operation_id": "list_ai_custom_rule_revisions",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_ai_custom_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (AiCustomRulesetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets",
                "operation_id": "list_ai_custom_rulesets",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_ai_memory_violation_results_endpoint = _Endpoint(
            settings={
                "response_type": (AiMemoryViolationResultsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/memory",
                "operation_id": "list_ai_memory_violation_results",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_ai_prompts_endpoint = _Endpoint(
            settings={
                "response_type": (AiPromptsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/prompts",
                "operation_id": "list_ai_prompts",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_custom_rule_revisions_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRuleRevisionsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}/revisions",
                "operation_id": "list_custom_rule_revisions",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_custom_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRulesetListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets",
                "operation_id": "list_custom_rulesets",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_multiple_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (GetMultipleRulesetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/rulesets",
                "operation_id": "list_multiple_rulesets",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (GetMultipleRulesetsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._list_sca_licenses_endpoint = _Endpoint(
            settings={
                "response_type": (LicensesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis-sca/licenses/list",
                "operation_id": "list_sca_licenses",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_static_analysis_codegen_rulesets_endpoint = _Endpoint(
            settings={
                "response_type": (SastRulesetsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/codegen/rulesets",
                "operation_id": "list_static_analysis_codegen_rulesets",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._revert_custom_rule_revision_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}/rules/{rule_name}/revisions/revert",
                "operation_id": "revert_custom_rule_revision",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "rule_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (RevertCustomRuleRevisionRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_ai_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/ai/rulesets/{ruleset_name}",
                "operation_id": "update_ai_custom_ruleset",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AiCustomRulesetUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_custom_ruleset_endpoint = _Endpoint(
            settings={
                "response_type": (CustomRulesetResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/static-analysis/custom/rulesets/{ruleset_name}",
                "operation_id": "update_custom_ruleset",
                "http_method": "PATCH",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "ruleset_name": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "ruleset_name",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CustomRulesetRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_ai_custom_rule(
        self,
        ruleset_name: str,
        body: AiCustomRuleRequest,
    ) -> AiCustomRuleResponse:
        """Create an AI custom rule.

        Create a new AI custom rule within a ruleset.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :type body: AiCustomRuleRequest
        :rtype: AiCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["body"] = body

        return self._create_ai_custom_rule_endpoint.call_with_http_info(**kwargs)

    def create_ai_custom_rule_revision(
        self,
        ruleset_name: str,
        rule_name: str,
        body: AiCustomRuleRevisionRequest,
    ) -> None:
        """Create an AI custom rule revision.

        Create a new revision for an AI custom rule.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :type body: AiCustomRuleRevisionRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        kwargs["body"] = body

        return self._create_ai_custom_rule_revision_endpoint.call_with_http_info(**kwargs)

    def create_ai_custom_ruleset(
        self,
        body: AiCustomRulesetRequest,
    ) -> AiCustomRulesetResponse:
        """Create an AI custom ruleset.

        Create a new AI custom ruleset for the authenticated organization.

        :type body: AiCustomRulesetRequest
        :rtype: AiCustomRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_ai_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def create_ai_memory_violation_result(
        self,
        body: AiMemoryViolationResultRequest,
    ) -> None:
        """Create an AI memory violation result.

        Add a new AI memory violation result for the authenticated organization.

        :type body: AiMemoryViolationResultRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_ai_memory_violation_result_endpoint.call_with_http_info(**kwargs)

    def create_custom_rule(
        self,
        ruleset_name: str,
        body: CustomRuleRequest,
    ) -> CustomRuleResponse:
        """Create Custom Rule.

        Create a new custom rule within a ruleset

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :type body: CustomRuleRequest
        :rtype: CustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["body"] = body

        return self._create_custom_rule_endpoint.call_with_http_info(**kwargs)

    def create_custom_rule_revision(
        self,
        ruleset_name: str,
        rule_name: str,
        body: CustomRuleRevisionRequest,
    ) -> None:
        """Create Custom Rule Revision.

        Create a new revision for a custom rule

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :type body: CustomRuleRevisionRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        kwargs["body"] = body

        return self._create_custom_rule_revision_endpoint.call_with_http_info(**kwargs)

    def create_custom_ruleset(
        self,
        body: CustomRulesetRequest,
    ) -> CustomRulesetResponse:
        """Create Custom Ruleset.

        Create a new custom ruleset for the authenticated organization.

        :type body: CustomRulesetRequest
        :rtype: CustomRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def create_sca_resolve_vulnerable_symbols(
        self,
        body: ResolveVulnerableSymbolsRequest,
    ) -> ResolveVulnerableSymbolsResponse:
        """POST request to resolve vulnerable symbols.

        :type body: ResolveVulnerableSymbolsRequest
        :rtype: ResolveVulnerableSymbolsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_sca_resolve_vulnerable_symbols_endpoint.call_with_http_info(**kwargs)

    def create_sca_result(
        self,
        body: ScaRequest,
    ) -> None:
        """Post dependencies for analysis.

        :type body: ScaRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_sca_result_endpoint.call_with_http_info(**kwargs)

    def create_sca_scan(
        self,
        body: McpScanRequest,
    ) -> McpScanRequestResponse:
        """Submit libraries for vulnerability scanning.

        :type body: McpScanRequest
        :rtype: McpScanRequestResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_sca_scan_endpoint.call_with_http_info(**kwargs)

    def create_static_analysis_ast(
        self,
        body: GetAstRequest,
    ) -> GetAstResponse:
        """Get AST for source code.

        Parse source code into an abstract syntax tree (AST) for the specified language.

        :type body: GetAstRequest
        :rtype: GetAstResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_static_analysis_ast_endpoint.call_with_http_info(**kwargs)

    def create_static_analysis_server_analysis(
        self,
        body: AnalysisRequest,
    ) -> AnalysisResponse:
        """Analyze code.

        Run static analysis rules against a source code file and return violations found.

        :type body: AnalysisRequest
        :rtype: AnalysisResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_static_analysis_server_analysis_endpoint.call_with_http_info(**kwargs)

    def delete_ai_custom_rule(
        self,
        ruleset_name: str,
        rule_name: str,
    ) -> None:
        """Delete an AI custom rule.

        Delete an AI custom rule by name within a ruleset.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        return self._delete_ai_custom_rule_endpoint.call_with_http_info(**kwargs)

    def delete_ai_custom_ruleset(
        self,
        ruleset_name: str,
    ) -> None:
        """Delete an AI custom ruleset.

        Delete an AI custom ruleset by name.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        return self._delete_ai_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def delete_ai_memory_violation_result(
        self,
        id: str,
    ) -> None:
        """Delete an AI memory violation result.

        Delete an AI memory violation result by its numeric identifier.

        :param id: The numeric identifier of the memory violation result.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_ai_memory_violation_result_endpoint.call_with_http_info(**kwargs)

    def delete_custom_rule(
        self,
        ruleset_name: str,
        rule_name: str,
    ) -> None:
        """Delete Custom Rule.

        Delete a custom rule

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        return self._delete_custom_rule_endpoint.call_with_http_info(**kwargs)

    def delete_custom_ruleset(
        self,
        ruleset_name: str,
    ) -> None:
        """Delete Custom Ruleset.

        Delete a custom ruleset

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        return self._delete_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_ai_custom_rule(
        self,
        ruleset_name: str,
        rule_name: str,
    ) -> AiCustomRuleResponse:
        """Get an AI custom rule.

        Get an AI custom rule by name within a ruleset.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :rtype: AiCustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        return self._get_ai_custom_rule_endpoint.call_with_http_info(**kwargs)

    def get_ai_custom_rule_revision(
        self,
        ruleset_name: str,
        rule_name: str,
        id: str,
    ) -> AiCustomRuleRevisionResponse:
        """Get an AI custom rule revision.

        Get a specific revision of an AI custom rule.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :param id: The revision identifier.
        :type id: str
        :rtype: AiCustomRuleRevisionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        kwargs["id"] = id

        return self._get_ai_custom_rule_revision_endpoint.call_with_http_info(**kwargs)

    def get_ai_custom_ruleset(
        self,
        ruleset_name: str,
    ) -> AiCustomRulesetResponse:
        """Get an AI custom ruleset.

        Get an AI custom ruleset by name.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :rtype: AiCustomRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        return self._get_ai_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_custom_rule(
        self,
        ruleset_name: str,
        rule_name: str,
    ) -> CustomRuleResponse:
        """Show Custom Rule.

        Get a custom rule by name

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :rtype: CustomRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        return self._get_custom_rule_endpoint.call_with_http_info(**kwargs)

    def get_custom_rule_revision(
        self,
        ruleset_name: str,
        rule_name: str,
        id: str,
    ) -> CustomRuleRevisionResponse:
        """Show Custom Rule Revision.

        Get a specific revision of a custom rule

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :param id: The revision ID
        :type id: str
        :rtype: CustomRuleRevisionResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        kwargs["id"] = id

        return self._get_custom_rule_revision_endpoint.call_with_http_info(**kwargs)

    def get_custom_ruleset(
        self,
        ruleset_name: str,
    ) -> CustomRulesetResponse:
        """Show Custom Ruleset.

        Get a custom ruleset by name

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :rtype: CustomRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        return self._get_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_sca_scan(
        self,
        job_id: str,
    ) -> ScanResultResponse:
        """Retrieve a dependency scan result.

        :param job_id: The job identifier returned when the scan was submitted.
        :type job_id: str
        :rtype: ScanResultResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["job_id"] = job_id

        return self._get_sca_scan_endpoint.call_with_http_info(**kwargs)

    def get_secrets_rules(
        self,
    ) -> SecretRuleArray:
        """Returns a list of Secrets rules.

        Returns a list of Secrets rules with ID, Pattern, Description, Priority, and SDS ID.

        :rtype: SecretRuleArray
        """
        kwargs: Dict[str, Any] = {}
        return self._get_secrets_rules_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_default_rulesets(
        self,
        language: str,
    ) -> DefaultRulesetsPerLanguageResponse:
        """Get default rulesets for a language.

        Get the default SAST ruleset names for a given programming language.

        :param language: The programming language for which to retrieve the default rulesets.
        :type language: str
        :rtype: DefaultRulesetsPerLanguageResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["language"] = language

        return self._get_static_analysis_default_rulesets_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_node_types(
        self,
        language: str,
    ) -> NodeTypesResponse:
        """Get node types for a language.

        Retrieve tree-sitter node type definitions for a given programming language.

        :param language: The programming language for which to retrieve node type definitions.
        :type language: str
        :rtype: NodeTypesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["language"] = language

        return self._get_static_analysis_node_types_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_ruleset(
        self,
        ruleset_name: str,
        *,
        include_tests: Union[bool, UnsetType] = unset,
        include_testing_rules: Union[bool, UnsetType] = unset,
    ) -> SastRulesetResponse:
        """Get a SAST ruleset.

        Get a SAST ruleset by name, including all its rules.

        :param ruleset_name: The name of the ruleset to retrieve.
        :type ruleset_name: str
        :param include_tests: When true, test cases for each rule are included in the response.
        :type include_tests: bool, optional
        :param include_testing_rules: When true, rules that are in testing mode are included in the response.
        :type include_testing_rules: bool, optional
        :rtype: SastRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        if include_tests is not unset:
            kwargs["include_tests"] = include_tests

        if include_testing_rules is not unset:
            kwargs["include_testing_rules"] = include_testing_rules

        return self._get_static_analysis_ruleset_endpoint.call_with_http_info(**kwargs)

    def get_static_analysis_tree_sitter_wasm(
        self,
        file: str,
    ) -> file_type:
        """Get tree-sitter WASM file.

        Download the WebAssembly binary for a tree-sitter grammar by file name.

        :param file: The name of the WASM file to download.
        :type file: str
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        kwargs["file"] = file

        return self._get_static_analysis_tree_sitter_wasm_endpoint.call_with_http_info(**kwargs)

    def list_ai_custom_rule_revisions(
        self,
        ruleset_name: str,
        rule_name: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> AiCustomRuleRevisionsResponse:
        """List AI custom rule revisions.

        Get all revisions for an AI custom rule.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :param page_offset: The offset for pagination.
        :type page_offset: int, optional
        :param page_limit: The maximum number of revisions to return.
        :type page_limit: int, optional
        :rtype: AiCustomRuleRevisionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_ai_custom_rule_revisions_endpoint.call_with_http_info(**kwargs)

    def list_ai_custom_rule_revisions_with_pagination(
        self,
        ruleset_name: str,
        rule_name: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[AiCustomRuleRevisionResponseData]:
        """List AI custom rule revisions.

        Provide a paginated version of :meth:`list_ai_custom_rule_revisions`, returning all items.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :param rule_name: The rule name.
        :type rule_name: str
        :param page_offset: The offset for pagination.
        :type page_offset: int, optional
        :param page_limit: The maximum number of revisions to return.
        :type page_limit: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[AiCustomRuleRevisionResponseData]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 100)
        endpoint = self._list_ai_custom_rule_revisions_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_offset_param": "page_offset",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_ai_custom_rulesets(
        self,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> AiCustomRulesetsResponse:
        """List AI custom rulesets.

        Get all AI custom rulesets for the authenticated organization.

        :param page_offset: The offset for pagination.
        :type page_offset: int, optional
        :param page_limit: The maximum number of rulesets to return.
        :type page_limit: int, optional
        :rtype: AiCustomRulesetsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_ai_custom_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_ai_memory_violation_results(
        self,
    ) -> AiMemoryViolationResultsResponse:
        """List AI memory violation results.

        Get all AI memory violation results for the authenticated organization.

        :rtype: AiMemoryViolationResultsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_ai_memory_violation_results_endpoint.call_with_http_info(**kwargs)

    def list_ai_prompts(
        self,
    ) -> AiPromptsResponse:
        """List AI prompts.

        Get all AI prompts, including default prompts and custom AI rule prompts for the authenticated organization.

        :rtype: AiPromptsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_ai_prompts_endpoint.call_with_http_info(**kwargs)

    def list_custom_rule_revisions(
        self,
        ruleset_name: str,
        rule_name: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> CustomRuleRevisionsResponse:
        """List Custom Rule Revisions.

        Get all revisions for a custom rule

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :param page_offset: Pagination offset
        :type page_offset: int, optional
        :param page_limit: Pagination limit
        :type page_limit: int, optional
        :rtype: CustomRuleRevisionsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_custom_rule_revisions_endpoint.call_with_http_info(**kwargs)

    def list_custom_rule_revisions_with_pagination(
        self,
        ruleset_name: str,
        rule_name: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[CustomRuleRevision]:
        """List Custom Rule Revisions.

        Provide a paginated version of :meth:`list_custom_rule_revisions`, returning all items.

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :param page_offset: Pagination offset
        :type page_offset: int, optional
        :param page_limit: Pagination limit
        :type page_limit: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[CustomRuleRevision]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 10)
        endpoint = self._list_custom_rule_revisions_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_offset_param": "page_offset",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_custom_rulesets(
        self,
    ) -> CustomRulesetListResponse:
        """List Custom Rulesets.

        Get all custom rulesets for the authenticated organization.

        :rtype: CustomRulesetListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_custom_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_multiple_rulesets(
        self,
        body: GetMultipleRulesetsRequest,
    ) -> GetMultipleRulesetsResponse:
        """Ruleset get multiple.

        Get rules for multiple rulesets in batch.

        :type body: GetMultipleRulesetsRequest
        :rtype: GetMultipleRulesetsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._list_multiple_rulesets_endpoint.call_with_http_info(**kwargs)

    def list_sca_licenses(
        self,
    ) -> LicensesListResponse:
        """Get the list of SPDX licenses.

        :rtype: LicensesListResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_sca_licenses_endpoint.call_with_http_info(**kwargs)

    def list_static_analysis_codegen_rulesets(
        self,
    ) -> SastRulesetsResponse:
        """List codegen rulesets.

        Get the rulesets relevant for code generation for the authenticated user.

        :rtype: SastRulesetsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_static_analysis_codegen_rulesets_endpoint.call_with_http_info(**kwargs)

    def revert_custom_rule_revision(
        self,
        ruleset_name: str,
        rule_name: str,
        body: RevertCustomRuleRevisionRequest,
    ) -> None:
        """Revert Custom Rule Revision.

        Revert a custom rule to a previous revision

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :param rule_name: The rule name
        :type rule_name: str
        :type body: RevertCustomRuleRevisionRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["rule_name"] = rule_name

        kwargs["body"] = body

        return self._revert_custom_rule_revision_endpoint.call_with_http_info(**kwargs)

    def update_ai_custom_ruleset(
        self,
        ruleset_name: str,
        body: AiCustomRulesetUpdateRequest,
    ) -> None:
        """Update an AI custom ruleset.

        Update the description of an existing AI custom ruleset.

        :param ruleset_name: The ruleset name.
        :type ruleset_name: str
        :type body: AiCustomRulesetUpdateRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["body"] = body

        return self._update_ai_custom_ruleset_endpoint.call_with_http_info(**kwargs)

    def update_custom_ruleset(
        self,
        ruleset_name: str,
        body: CustomRulesetRequest,
    ) -> CustomRulesetResponse:
        """Update Custom Ruleset.

        Update an existing custom ruleset

        :param ruleset_name: The ruleset name
        :type ruleset_name: str
        :type body: CustomRulesetRequest
        :rtype: CustomRulesetResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["ruleset_name"] = ruleset_name

        kwargs["body"] = body

        return self._update_custom_ruleset_endpoint.call_with_http_info(**kwargs)
