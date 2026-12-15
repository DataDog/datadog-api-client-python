# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union

from datadog_api_client_core.api_client import ApiClient, Endpoint as _Endpoint, package_user_agent
from datadog_api_client_core.configuration import Configuration
from datadog_api_client_core.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client_security_findings.v2.model.list_findings_response import ListFindingsResponse
from datadog_api_client_security_findings.v2.model.finding_evaluation import FindingEvaluation
from datadog_api_client_security_findings.v2.model.finding_status import FindingStatus
from datadog_api_client_security_findings.v2.model.finding_vulnerability_type import FindingVulnerabilityType
from datadog_api_client_security_findings.v2.model.finding import Finding
from datadog_api_client_security_findings.v2.model.get_finding_response import GetFindingResponse
from datadog_api_client_security_findings.v2.model.list_security_findings_response import ListSecurityFindingsResponse
from datadog_api_client_security_findings.v2.model.security_findings_sort import SecurityFindingsSort
from datadog_api_client_security_findings.v2.model.security_findings_data import SecurityFindingsData
from datadog_api_client_security_findings.v2.model.assignee_response import AssigneeResponse
from datadog_api_client_security_findings.v2.model.assignee_request import AssigneeRequest
from datadog_api_client_security_findings.v2.model.default_inbox_rules_response import DefaultInboxRulesResponse
from datadog_api_client_security_findings.v2.model.default_inbox_rule_response import DefaultInboxRuleResponse
from datadog_api_client_security_findings.v2.model.due_date_rules_response import DueDateRulesResponse
from datadog_api_client_security_findings.v2.model.due_date_rule_response import DueDateRuleResponse
from datadog_api_client_security_findings.v2.model.due_date_rule_create_request import DueDateRuleCreateRequest
from datadog_api_client_security_findings.v2.model.due_date_rule_reorder_response import DueDateRuleReorderResponse
from datadog_api_client_security_findings.v2.model.due_date_rule_reorder_request import DueDateRuleReorderRequest
from datadog_api_client_security_findings.v2.model.due_date_rule_update_request import DueDateRuleUpdateRequest
from datadog_api_client_security_findings.v2.model.inbox_rules_response import InboxRulesResponse
from datadog_api_client_security_findings.v2.model.inbox_rule_response import InboxRuleResponse
from datadog_api_client_security_findings.v2.model.inbox_rule_create_request import InboxRuleCreateRequest
from datadog_api_client_security_findings.v2.model.inbox_rule_reorder_response import InboxRuleReorderResponse
from datadog_api_client_security_findings.v2.model.inbox_rule_reorder_request import InboxRuleReorderRequest
from datadog_api_client_security_findings.v2.model.inbox_rule_update_request import InboxRuleUpdateRequest
from datadog_api_client_security_findings.v2.model.mute_rules_response import MuteRulesResponse
from datadog_api_client_security_findings.v2.model.mute_rule_response import MuteRuleResponse
from datadog_api_client_security_findings.v2.model.mute_rule_create_request import MuteRuleCreateRequest
from datadog_api_client_security_findings.v2.model.mute_rule_reorder_response import MuteRuleReorderResponse
from datadog_api_client_security_findings.v2.model.mute_rule_reorder_request import MuteRuleReorderRequest
from datadog_api_client_security_findings.v2.model.mute_rule_update_request import MuteRuleUpdateRequest
from datadog_api_client_security_findings.v2.model.severity_modifier_rules_response import SeverityModifierRulesResponse
from datadog_api_client_security_findings.v2.model.severity_modifier_rule_response import SeverityModifierRuleResponse
from datadog_api_client_security_findings.v2.model.severity_modifier_rule_create_request import (
    SeverityModifierRuleCreateRequest,
)
from datadog_api_client_security_findings.v2.model.severity_modifier_rule_reorder_response import (
    SeverityModifierRuleReorderResponse,
)
from datadog_api_client_security_findings.v2.model.severity_modifier_rule_reorder_request import (
    SeverityModifierRuleReorderRequest,
)
from datadog_api_client_security_findings.v2.model.severity_modifier_rule_update_request import (
    SeverityModifierRuleUpdateRequest,
)
from datadog_api_client_security_findings.v2.model.ticket_creation_rules_response import TicketCreationRulesResponse
from datadog_api_client_security_findings.v2.model.ticket_creation_rule_response import TicketCreationRuleResponse
from datadog_api_client_security_findings.v2.model.ticket_creation_rule_create_request import (
    TicketCreationRuleCreateRequest,
)
from datadog_api_client_security_findings.v2.model.ticket_creation_rule_reorder_response import (
    TicketCreationRuleReorderResponse,
)
from datadog_api_client_security_findings.v2.model.ticket_creation_rule_reorder_request import (
    TicketCreationRuleReorderRequest,
)
from datadog_api_client_security_findings.v2.model.ticket_creation_rule_update_request import (
    TicketCreationRuleUpdateRequest,
)
from datadog_api_client_security_findings.v2.model.detach_case_request import DetachCaseRequest
from datadog_api_client_security_findings.v2.model.finding_case_response_array import FindingCaseResponseArray
from datadog_api_client_security_findings.v2.model.create_case_request_array import CreateCaseRequestArray
from datadog_api_client_security_findings.v2.model.finding_case_response import FindingCaseResponse
from datadog_api_client_security_findings.v2.model.attach_case_request import AttachCaseRequest
from datadog_api_client_security_findings.v2.model.attach_jira_issue_request import AttachJiraIssueRequest
from datadog_api_client_security_findings.v2.model.create_jira_issue_request_array import CreateJiraIssueRequestArray
from datadog_api_client_security_findings.v2.model.attach_linear_issue_request import AttachLinearIssueRequest
from datadog_api_client_security_findings.v2.model.create_linear_issue_request_array import (
    CreateLinearIssueRequestArray,
)
from datadog_api_client_security_findings.v2.model.mute_findings_response import MuteFindingsResponse
from datadog_api_client_security_findings.v2.model.mute_findings_request import MuteFindingsRequest
from datadog_api_client_security_findings.v2.model.finding_notification_rule_list_response import (
    FindingNotificationRuleListResponse,
)
from datadog_api_client_security_findings.v2.model.finding_notification_rule_response import (
    FindingNotificationRuleResponse,
)
from datadog_api_client_security_findings.v2.model.create_finding_notification_rule_request import (
    CreateFindingNotificationRuleRequest,
)
from datadog_api_client_security_findings.v2.model.finding_notification_preview_response import (
    FindingNotificationPreviewResponse,
)
from datadog_api_client_security_findings.v2.model.preview_finding_notification_rule_request import (
    PreviewFindingNotificationRuleRequest,
)
from datadog_api_client_security_findings.v2.model.update_finding_notification_rule_request import (
    UpdateFindingNotificationRuleRequest,
)
from datadog_api_client_security_findings.v2.model.security_findings_search_request import SecurityFindingsSearchRequest
from datadog_api_client_security_findings.v2.model.attach_service_now_ticket_request import (
    AttachServiceNowTicketRequest,
)
from datadog_api_client_security_findings.v2.model.create_service_now_ticket_request_array import (
    CreateServiceNowTicketRequestArray,
)
from datadog_api_client_security_findings.v2.model.severity_override_response import SeverityOverrideResponse
from datadog_api_client_security_findings.v2.model.severity_override_request import SeverityOverrideRequest
from datadog_api_client_security_findings.version import __version__

_USER_AGENT = package_user_agent("security-findings", __version__)


class SecurityFindingsApi:
    """
    Search and triage security findings, create cases and tickets for them, and manage automation rules.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._attach_case_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases/{case_id}",
                "operation_id": "attach_case",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "case_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "case_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (AttachCaseRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_jira_issue_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/jira_issues",
                "operation_id": "attach_jira_issue",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachJiraIssueRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_linear_issue_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/linear_issues",
                "operation_id": "attach_linear_issue",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachLinearIssueRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._attach_service_now_ticket_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/servicenow_tickets",
                "operation_id": "attach_service_now_ticket",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AttachServiceNowTicketRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_cases_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases",
                "operation_id": "create_cases",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateCaseRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_jira_issues_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/jira_issues",
                "operation_id": "create_jira_issues",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateJiraIssueRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_linear_issues_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/linear_issues",
                "operation_id": "create_linear_issues",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateLinearIssueRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules",
                "operation_id": "create_security_findings_automation_due_date_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules",
                "operation_id": "create_security_findings_automation_inbox_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules",
                "operation_id": "create_security_findings_automation_mute_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules",
                "operation_id": "create_security_findings_automation_severity_modifier_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules",
                "operation_id": "create_security_findings_automation_ticket_creation_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules",
                "operation_id": "create_security_findings_notification_rule",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateFindingNotificationRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_service_now_tickets_endpoint = _Endpoint(
            settings={
                "response_type": (FindingCaseResponseArray,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/servicenow_tickets",
                "operation_id": "create_service_now_tickets",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateServiceNowTicketRequestArray,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_due_date_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_inbox_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_mute_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_severity_modifier_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "delete_security_findings_automation_ticket_creation_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "delete_security_findings_notification_rule",
                "http_method": "DELETE",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._detach_case_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/cases",
                "operation_id": "detach_case",
                "http_method": "DELETE",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DetachCaseRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._disable_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}/disable",
                "operation_id": "disable_security_findings_automation_default_inbox_rule",
                "http_method": "POST",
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

        self._enable_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}/enable",
                "operation_id": "enable_security_findings_automation_default_inbox_rule",
                "http_method": "POST",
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

        self._get_finding_endpoint = _Endpoint(
            settings={
                "response_type": (GetFindingResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/posture_management/findings/{finding_id}",
                "operation_id": "get_finding",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "finding_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "finding_id",
                    "location": "path",
                },
                "snapshot_timestamp": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "snapshot_timestamp",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_default_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_default_inbox_rule",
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

        self._get_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_due_date_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_inbox_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_mute_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_severity_modifier_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "get_security_findings_automation_ticket_creation_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "get_security_findings_notification_rule",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/posture_management/findings",
                "operation_id": "list_findings",
                "http_method": "GET",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 1000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "snapshot_timestamp": {
                    "validation": {
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "snapshot_timestamp",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_evaluation_changed_at": {
                    "openapi_types": (str,),
                    "attribute": "filter[evaluation_changed_at]",
                    "location": "query",
                },
                "filter_muted": {
                    "openapi_types": (bool,),
                    "attribute": "filter[muted]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_id]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule_name]",
                    "location": "query",
                },
                "filter_resource_type": {
                    "openapi_types": (str,),
                    "attribute": "filter[resource_type]",
                    "location": "query",
                },
                "filter_resource_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[@resource_id]",
                    "location": "query",
                },
                "filter_discovery_timestamp": {
                    "openapi_types": (str,),
                    "attribute": "filter[discovery_timestamp]",
                    "location": "query",
                },
                "filter_evaluation": {
                    "openapi_types": (FindingEvaluation,),
                    "attribute": "filter[evaluation]",
                    "location": "query",
                },
                "filter_status": {
                    "openapi_types": (FindingStatus,),
                    "attribute": "filter[status]",
                    "location": "query",
                },
                "filter_vulnerability_type": {
                    "openapi_types": ([FindingVulnerabilityType],),
                    "attribute": "filter[vulnerability_type]",
                    "location": "query",
                    "collection_format": "multi",
                },
                "detailed_findings": {
                    "openapi_types": (bool,),
                    "attribute": "detailed_findings",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListSecurityFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings",
                "operation_id": "list_security_findings",
                "http_method": "GET",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "page_cursor": {
                    "openapi_types": (str,),
                    "attribute": "page[cursor]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 150,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (SecurityFindingsSort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_default_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DefaultInboxRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/default_inbox_rules",
                "operation_id": "list_security_findings_automation_default_inbox_rules",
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

        self._list_security_findings_automation_due_date_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules",
                "operation_id": "list_security_findings_automation_due_date_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules",
                "operation_id": "list_security_findings_automation_inbox_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_mute_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules",
                "operation_id": "list_security_findings_automation_mute_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_severity_modifier_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules",
                "operation_id": "list_security_findings_automation_severity_modifier_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_automation_ticket_creation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules",
                "operation_id": "list_security_findings_automation_ticket_creation_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_security_findings_notification_rules_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules",
                "operation_id": "list_security_findings_notification_rules",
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
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._mute_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (MuteFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/mute",
                "operation_id": "mute_security_findings",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteFindingsRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_due_date_rules_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/reorder",
                "operation_id": "reorder_security_findings_automation_due_date_rules",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_inbox_rules_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/reorder",
                "operation_id": "reorder_security_findings_automation_inbox_rules",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_mute_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/reorder",
                "operation_id": "reorder_security_findings_automation_mute_rules",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_severity_modifier_rules_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/reorder",
                "operation_id": "reorder_security_findings_automation_severity_modifier_rules",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._reorder_security_findings_automation_ticket_creation_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleReorderResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/reorder",
                "operation_id": "reorder_security_findings_automation_ticket_creation_rules",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleReorderRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._search_security_findings_endpoint = _Endpoint(
            settings={
                "response_type": (ListSecurityFindingsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/search",
                "operation_id": "search_security_findings",
                "http_method": "POST",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SecurityFindingsSearchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._send_security_findings_notification_preview_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationPreviewResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/preview",
                "operation_id": "send_security_findings_notification_preview",
                "http_method": "POST",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (PreviewFindingNotificationRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_findings_assignee_endpoint = _Endpoint(
            settings={
                "response_type": (AssigneeResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/assignee",
                "operation_id": "update_findings_assignee",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (AssigneeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_findings_severity_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityOverrideResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/severity",
                "operation_id": "update_findings_severity",
                "http_method": "PATCH",
                "version": "v2",
                "user_agent": _USER_AGENT,
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (SeverityOverrideRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_due_date_rule_endpoint = _Endpoint(
            settings={
                "response_type": (DueDateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/due_date_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_due_date_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (DueDateRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_inbox_rule_endpoint = _Endpoint(
            settings={
                "response_type": (InboxRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/inbox_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_inbox_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (InboxRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_mute_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MuteRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/mute_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_mute_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MuteRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_severity_modifier_rule_endpoint = _Endpoint(
            settings={
                "response_type": (SeverityModifierRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/severity_modifier_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_severity_modifier_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (SeverityModifierRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_automation_ticket_creation_rule_endpoint = _Endpoint(
            settings={
                "response_type": (TicketCreationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/automation/ticket_creation_rules/{rule_id}",
                "operation_id": "update_security_findings_automation_ticket_creation_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "rule_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TicketCreationRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_security_findings_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (FindingNotificationRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security/findings/notification_rules/{notification_rule_id}",
                "operation_id": "update_security_findings_notification_rule",
                "http_method": "PUT",
                "version": "v2",
                "unstable": True,
                "user_agent": _USER_AGENT,
            },
            params_map={
                "notification_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "notification_rule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateFindingNotificationRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def attach_case(
        self,
        case_id: str,
        body: AttachCaseRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a case.

        Attach security findings to a case.
        Identify the existing Case Management case with the ``case_id`` path parameter, using the case ``id`` or ``key`` that ``SearchCases`` or ``CreateCases`` returns. To open a new case for security findings, use ``CreateCases`` instead.
        You can attach up to 100 security findings per case. Security findings that are already attached to another case will be detached from their previous case and attached to the specified case.

        :param case_id: Unique identifier (UUID) or key (for example, ``PROJ-123`` ) of the case to attach security findings to.
        :type case_id: str
        :type body: AttachCaseRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["case_id"] = case_id

        kwargs["body"] = body

        return self._attach_case_endpoint.call_with_http_info(**kwargs)

    def attach_jira_issue(
        self,
        body: AttachJiraIssueRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a Jira issue.

        Attach security findings to a Jira issue by providing the Jira issue URL.
        You can attach up to 100 security findings per Jira issue. If the Jira issue is not linked to any case, this operation will create a case for the security findings and link the Jira issue to the newly created case. To configure the Jira integration, see `Bidirectional ticket syncing with Jira <https://docs.datadoghq.com/security/ticketing_integrations/#bidirectional-ticket-syncing-with-jira>`_. Security findings that are already attached to another Jira issue will be detached from their previous Jira issue and attached to the specified Jira issue.

        :type body: AttachJiraIssueRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_jira_issue_endpoint.call_with_http_info(**kwargs)

    def attach_linear_issue(
        self,
        body: AttachLinearIssueRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a Linear issue.

        Attach security findings to a Linear issue by providing the Linear issue URL.
        You can attach up to 100 security findings per Linear issue. If the Linear issue is not linked to any case, this operation will create a case for the security findings and link the Linear issue to the newly created case. Security findings that are already attached to another Linear issue will be detached from their previous Linear issue and attached to the specified Linear issue.

        :type body: AttachLinearIssueRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_linear_issue_endpoint.call_with_http_info(**kwargs)

    def attach_service_now_ticket(
        self,
        body: AttachServiceNowTicketRequest,
    ) -> FindingCaseResponse:
        """Attach security findings to a ServiceNow ticket.

        Attach security findings to a ServiceNow ticket by providing the ServiceNow ticket URL.
        You can attach up to 100 security findings per ServiceNow ticket. If the ServiceNow ticket is not linked to any case, this operation will create a case for the security findings and link the ServiceNow ticket to the newly created case. Security findings that are already attached to another ServiceNow ticket will be detached from their previous ServiceNow ticket and attached to the specified ServiceNow ticket.

        :type body: AttachServiceNowTicketRequest
        :rtype: FindingCaseResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._attach_service_now_ticket_endpoint.call_with_http_info(**kwargs)

    def create_cases(
        self,
        body: CreateCaseRequestArray,
    ) -> FindingCaseResponseArray:
        """Create cases for security findings.

        Create cases for security findings.
        To add security findings to a case that already exists, use ``AttachCase`` instead.
        You can create up to 50 cases per request and associate up to 100 security findings per case. Security findings that are already attached to another case will be detached from their previous case and attached to the newly created case.

        :type body: CreateCaseRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_cases_endpoint.call_with_http_info(**kwargs)

    def create_jira_issues(
        self,
        body: CreateJiraIssueRequestArray,
    ) -> FindingCaseResponseArray:
        """Create Jira issues for security findings.

        Create Jira issues for security findings.
        This operation creates a case in Datadog and a Jira issue linked to that case for bidirectional sync between Datadog and Jira. To configure the Jira integration, see `Bidirectional ticket syncing with Jira <https://docs.datadoghq.com/security/ticketing_integrations/#bidirectional-ticket-syncing-with-jira>`_. You can create up to 50 Jira issues per request and associate up to 100 security findings per Jira issue. Security findings that are already attached to another Jira issue will be detached from their previous Jira issue and attached to the newly created Jira issue.

        :type body: CreateJiraIssueRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_jira_issues_endpoint.call_with_http_info(**kwargs)

    def create_linear_issues(
        self,
        body: CreateLinearIssueRequestArray,
    ) -> FindingCaseResponseArray:
        """Create Linear issues for security findings.

        Create Linear issues for security findings.
        This operation creates a case in Datadog and a Linear issue linked to that case for bidirectional sync between Datadog and Linear. You can create up to 50 Linear issues per request and associate up to 100 security findings per Linear issue. Security findings that are already attached to another Linear issue will be detached from their previous Linear issue and attached to the newly created Linear issue.

        :type body: CreateLinearIssueRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_linear_issues_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_due_date_rule(
        self,
        body: DueDateRuleCreateRequest,
    ) -> DueDateRuleResponse:
        """Create a due date rule.

        Create a due date rule for the current organization.
        The rule sets a due date on every finding that matches ``rule.finding_types`` , ``rule.query`` , and
        a severity listed in ``action.due_days_per_severity``. It applies immediately to new findings;
        Existing findings can take up to two hours to update.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationDueDateRules``. An organization can have at most 1,000 due date rules;
        creating more fails with a ``422`` error.

        :type body: DueDateRuleCreateRequest
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_inbox_rule(
        self,
        body: InboxRuleCreateRequest,
    ) -> InboxRuleResponse:
        """Create an inbox rule.

        Create an inbox rule for the current organization.
        The rule adds every finding that matches ``rule.finding_types`` and ``rule.query`` to the
        Security Inbox. It applies immediately to new findings; existing findings can
        take up to two hours to update. Use inbox rules to surface findings that the Datadog default inbox rules
        ( ``ListSecurityFindingsAutomationDefaultInboxRules`` ) don't cover.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationInboxRules``. An organization can have at most 1,000 inbox rules;
        creating more fails with a ``422`` error.

        :type body: InboxRuleCreateRequest
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_mute_rule(
        self,
        body: MuteRuleCreateRequest,
    ) -> MuteRuleResponse:
        """Create a mute rule.

        Create a mute rule for the current organization.
        The rule mutes every finding that matches ``rule.finding_types`` and ``rule.query`` , with the
        reason in ``action.reason`` , until ``action.expire_at`` if set. It applies immediately to
        new findings; existing findings can take up to two hours to update. Use a rule to keep
        muting a class of findings, including ones detected later. To mute or unmute specific
        findings by ID as a one-time action, use ``MuteSecurityFindings`` instead. Mute rules don't change
        manually muted findings.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationMuteRules``. An organization can have at most 1,000 mute rules;
        creating more fails with a ``422`` error.

        :type body: MuteRuleCreateRequest
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_severity_modifier_rule(
        self,
        body: SeverityModifierRuleCreateRequest,
    ) -> SeverityModifierRuleResponse:
        """Create a severity modifier rule.

        Create a severity modifier rule for the current organization.
        The rule changes the severity of every finding that matches ``rule.finding_types`` and
        ``rule.query``. It applies immediately to new findings; existing findings can
        take up to two hours to update. Use a rule to continuously adjust the severity of a class of findings,
        such as all findings in a development environment. To override the severity of specific
        findings by ID as a one-time action, use ``UpdateFindingsSeverity`` instead. ``UpdateFindingsSeverity`` can't
        override or clear a severity set by a rule.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationSeverityModifierRules``. An organization can have at most 1,000 severity modifier rules;
        creating more fails with a ``422`` error.

        :type body: SeverityModifierRuleCreateRequest
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_automation_ticket_creation_rule(
        self,
        body: TicketCreationRuleCreateRequest,
    ) -> TicketCreationRuleResponse:
        """Create a ticket creation rule.

        Create a ticket creation rule for the current organization.
        The rule automatically creates tickets for new findings that match ``rule.finding_types`` and
        ``rule.query`` , in the project set by ``action.target`` and ``action.project_id``. It doesn't
        create tickets for findings that existed before the rule. Use a rule to create tickets for findings
        continuously as Datadog detects them. To create tickets for specific existing findings, use
        ``CreateJiraIssues`` or ``CreateCases`` instead.
        Datadog adds the new rule to the end of the evaluation order. To move it, use
        ``ReorderSecurityFindingsAutomationTicketCreationRules``. An organization can have at most 1,000 ticket creation rules;
        creating more fails with a ``422`` error.

        :type body: TicketCreationRuleCreateRequest
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def create_security_findings_notification_rule(
        self,
        body: CreateFindingNotificationRuleRequest,
    ) -> FindingNotificationRuleResponse:
        """Create a findings notification rule.

        Create a notification rule for security findings and return the created rule. An organization can have at most 1,000 findings notification rules; past that, the request returns 429. Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409. Trial organizations can't use email address targets: the request returns 400.

        :type body: CreateFindingNotificationRuleRequest
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

    def create_service_now_tickets(
        self,
        body: CreateServiceNowTicketRequestArray,
    ) -> FindingCaseResponseArray:
        """Create ServiceNow tickets for security findings.

        Create ServiceNow tickets for security findings.
        This operation creates a case in Datadog and a ServiceNow ticket linked to that case for bidirectional sync between Datadog and ServiceNow. You can create up to 50 ServiceNow tickets per request and associate up to 100 security findings per ServiceNow ticket. Security findings that are already attached to another ServiceNow ticket will be detached from their previous ServiceNow ticket and attached to the newly created ServiceNow ticket.

        :type body: CreateServiceNowTicketRequestArray
        :rtype: FindingCaseResponseArray
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_service_now_tickets_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a due date rule.

        Delete a due date rule by ID.
        Deleting the rule removes the due dates it set on findings, unless another due date rule
        matches them. Existing findings can take up to two hours to update. You can't restore a deleted rule. To stop a rule temporarily,
        update it with ``enabled: false`` instead.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete an inbox rule.

        Delete an inbox rule by ID.
        Datadog removes findings that the rule added from the Security Inbox, unless another inbox rule
        matches them. Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a mute rule.

        Delete a mute rule by ID.
        Datadog unmutes findings that the rule muted, unless another mute rule matches them. Manually
        muted findings stay muted. Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead. Disabling a rule has the same effect on findings as deleting it.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a severity modifier rule.

        Delete a severity modifier rule by ID.
        Unresolved findings whose severity the rule changed go back to their Datadog severity, unless
        another severity modifier rule matches them. Resolved findings keep the severity they had.
        Existing findings can take up to two hours to update.
        You can't restore a deleted rule. To stop a rule temporarily, update it with ``enabled: false``
        instead.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
    ) -> None:
        """Delete a ticket creation rule.

        Delete a ticket creation rule by ID.
        Tickets that the rule already created stay attached to their findings and aren't deleted.
        You can't restore a deleted rule. To stop a rule temporarily, update it with
        ``enabled: false`` instead.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def delete_security_findings_notification_rule(
        self,
        notification_rule_id: str,
    ) -> None:
        """Delete a findings notification rule.

        Delete a notification rule for security findings.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        return self._delete_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

    def detach_case(
        self,
        body: DetachCaseRequest,
    ) -> None:
        """Detach security findings from their case.

        Detach security findings from their case.
        This operation dissociates security findings from their associated cases without deleting the cases themselves. List the security findings to detach in ``data.relationships.findings``. The API detaches each one from its current case, so you don't need to pass a case ID. You can detach security findings from multiple different cases in a single request, with a limit of 100 security findings per request. Security findings that are not currently attached to any case will be ignored.

        :type body: DetachCaseRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._detach_case_endpoint.call_with_http_info(**kwargs)

    def disable_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Disable a default inbox rule.

        Disable a default inbox rule for the current organization.
        A disabled default rule stops adding the findings that match its ``rule`` to the Security
        Inbox, and Datadog removes findings it added from the inbox unless another inbox rule matches them.
        Disable a default rule when it doesn't fit how your organization reviews findings. To add your own
        rules, use ``CreateSecurityFindingsAutomationInboxRule``. Only ``enabled``
        changes. Existing findings can take up to two hours to update. To turn it back on, use ``EnableSecurityFindingsAutomationDefaultInboxRule``.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._disable_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def enable_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Enable a default inbox rule.

        Enable a default inbox rule for the current organization.
        An enabled default rule adds the findings that match its ``rule`` to the Security Inbox.
        Default rules are enabled unless the organization disabled them. Only ``enabled`` changes;
        the rule's ``name`` , ``rule`` , and ``action`` stay managed by Datadog. Existing findings can take up to two hours to update.
        To turn it off again, use
        ``DisableSecurityFindingsAutomationDefaultInboxRule``.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._enable_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def get_finding(
        self,
        finding_id: str,
        *,
        snapshot_timestamp: Union[int, UnsetType] = unset,
    ) -> GetFindingResponse:
        """Get a finding.

        Returns a single finding with message and resource configuration.

        :param finding_id: The ID of the finding.
        :type finding_id: str
        :param snapshot_timestamp: Return the finding for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :rtype: GetFindingResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["finding_id"] = finding_id

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        return self._get_finding_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_default_inbox_rule(
        self,
        rule_id: str,
    ) -> DefaultInboxRuleResponse:
        """Get a default inbox rule.

        Get the details of a default inbox rule by ID.
        Datadog manages default inbox rules. Their name, rule, and action are
        read-only, and each organization can change only whether they are enabled.

        :param rule_id: The ID of the default inbox rule.
            Known default rule IDs include: ``identity_risk_default_rule`` ,
            ``secret_default_rule`` , ``library_vulnerability_default_rule`` ,
            ``attack_path_default_rule`` , ``host_and_container_vulnerability_default_rule`` ,
            ``runtime_code_vulnerability_default_rule`` , ``iac_misconfiguration_default_rule`` ,
            and ``misconfiguration_default_rule``. Datadog can add new default rules
            over time.
        :type rule_id: str
        :rtype: DefaultInboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_default_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
    ) -> DueDateRuleResponse:
        """Get a due date rule.

        Get the details of a due date rule by ID.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
    ) -> InboxRuleResponse:
        """Get an inbox rule.

        Get the details of an inbox rule by ID.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
    ) -> MuteRuleResponse:
        """Get a mute rule.

        Get the details of a mute rule by ID.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
    ) -> SeverityModifierRuleResponse:
        """Get a severity modifier rule.

        Get the details of a severity modifier rule by ID.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
    ) -> TicketCreationRuleResponse:
        """Get a ticket creation rule.

        Get the details of a ticket creation rule by ID.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._get_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def get_security_findings_notification_rule(
        self,
        notification_rule_id: str,
    ) -> FindingNotificationRuleResponse:
        """Get a findings notification rule.

        Get the details of a notification rule for security findings.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        return self._get_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)

    def list_findings(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        snapshot_timestamp: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_evaluation_changed_at: Union[str, UnsetType] = unset,
        filter_muted: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_resource_type: Union[str, UnsetType] = unset,
        filter_resource_id: Union[str, UnsetType] = unset,
        filter_discovery_timestamp: Union[str, UnsetType] = unset,
        filter_evaluation: Union[FindingEvaluation, UnsetType] = unset,
        filter_status: Union[FindingStatus, UnsetType] = unset,
        filter_vulnerability_type: Union[List[FindingVulnerabilityType], UnsetType] = unset,
        detailed_findings: Union[bool, UnsetType] = unset,
    ) -> ListFindingsResponse:
        """List findings.

        Get a list of findings. These include both misconfigurations and identity risks.

        **Note** : To filter and return only identity risks, add the following query parameter: ``?filter[tags]=dd_rule_type:ciem``

        **Filtering**

        Filters can be applied by appending query parameters to the URL.

        * Using a single filter: ``?filter[attribute_key]=attribute_value``
        * Chaining filters: ``?filter[attribute_key]=attribute_value&filter[attribute_key]=attribute_value...``
        * Filtering on tags: ``?filter[tags]=tag_key:tag_value&filter[tags]=tag_key_2:tag_value_2``

        Here, ``attribute_key`` can be any of the filter keys described further below.

        Query parameters of type ``integer`` support comparison operators ( ``>`` , ``>=`` , ``<`` , ``<=`` ). This is particularly useful when filtering by ``evaluation_changed_at`` or ``resource_discovery_timestamp``. For example: ``?filter[evaluation_changed_at]=>20123123121``.

        You can also use the negation operator on strings. For example, use ``filter[resource_type]=-aws*`` to filter for any non-AWS resources.

        The operator must come after the equal sign. For example, to filter with the ``>=`` operator, add the operator after the equal sign: ``filter[evaluation_changed_at]=>=1678809373257``.

        Query parameters must be only among the documented ones and with values of correct types. Duplicated query parameters (e.g. ``filter[status]=low&filter[status]=info`` ) are not allowed.

        **Additional extension fields**

        Additional extension fields are available for some findings.

        The data is available when you include the query parameter ``?detailed_findings=true`` in the request.

        The following fields are available for findings:

        * ``external_id`` : The resource external ID related to the finding.
        * ``description`` : The description and remediation steps for the finding.
        * ``datadog_link`` : The Datadog relative link for the finding.
        * ``ip_addresses`` : The list of private IP addresses for the resource related to the finding.

        **Response**

        The response includes an array of finding objects, pagination metadata, and a count of items that match the query.

        Each finding object contains the following:

        * The finding ID that can be used in a ``GetFinding`` request to retrieve the full finding details.
        * Core attributes, including status, evaluation, high-level resource details, muted state, and rule details.
        * ``evaluation_changed_at`` and ``resource_discovery_date`` time stamps.
        * An array of associated tags.

        :param page_limit: Limit the number of findings returned. Must be <= 1000.
        :type page_limit: int, optional
        :param snapshot_timestamp: Return findings for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :param page_cursor: Return the next page of findings pointed to by the cursor.
        :type page_cursor: str, optional
        :param filter_tags: Return findings that have these associated tags (repeatable).
        :type filter_tags: str, optional
        :param filter_evaluation_changed_at: Return findings that have changed from pass to fail or vice versa on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_evaluation_changed_at: str, optional
        :param filter_muted: Set to ``true`` to return findings that are muted. Set to ``false`` to return unmuted findings.
        :type filter_muted: bool, optional
        :param filter_rule_id: Return findings for the specified rule ID.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Return findings for the specified rule.
        :type filter_rule_name: str, optional
        :param filter_resource_type: Return only findings for the specified resource type.
        :type filter_resource_type: str, optional
        :param filter_resource_id: Return only findings for the specified resource id.
        :type filter_resource_id: str, optional
        :param filter_discovery_timestamp: Return findings that were found on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_discovery_timestamp: str, optional
        :param filter_evaluation: Return only ``pass`` or ``fail`` findings.
        :type filter_evaluation: FindingEvaluation, optional
        :param filter_status: Return only findings with the specified status.
        :type filter_status: FindingStatus, optional
        :param filter_vulnerability_type: Return findings that match the selected vulnerability types (repeatable).
        :type filter_vulnerability_type: [FindingVulnerabilityType], optional
        :param detailed_findings: Return additional fields for some findings.
        :type detailed_findings: bool, optional
        :rtype: ListFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_evaluation_changed_at is not unset:
            kwargs["filter_evaluation_changed_at"] = filter_evaluation_changed_at

        if filter_muted is not unset:
            kwargs["filter_muted"] = filter_muted

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_resource_type is not unset:
            kwargs["filter_resource_type"] = filter_resource_type

        if filter_resource_id is not unset:
            kwargs["filter_resource_id"] = filter_resource_id

        if filter_discovery_timestamp is not unset:
            kwargs["filter_discovery_timestamp"] = filter_discovery_timestamp

        if filter_evaluation is not unset:
            kwargs["filter_evaluation"] = filter_evaluation

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_vulnerability_type is not unset:
            kwargs["filter_vulnerability_type"] = filter_vulnerability_type

        if detailed_findings is not unset:
            kwargs["detailed_findings"] = detailed_findings

        return self._list_findings_endpoint.call_with_http_info(**kwargs)

    def list_findings_with_pagination(
        self,
        *,
        page_limit: Union[int, UnsetType] = unset,
        snapshot_timestamp: Union[int, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_evaluation_changed_at: Union[str, UnsetType] = unset,
        filter_muted: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_resource_type: Union[str, UnsetType] = unset,
        filter_resource_id: Union[str, UnsetType] = unset,
        filter_discovery_timestamp: Union[str, UnsetType] = unset,
        filter_evaluation: Union[FindingEvaluation, UnsetType] = unset,
        filter_status: Union[FindingStatus, UnsetType] = unset,
        filter_vulnerability_type: Union[List[FindingVulnerabilityType], UnsetType] = unset,
        detailed_findings: Union[bool, UnsetType] = unset,
    ) -> collections.abc.Iterable[Finding]:
        """List findings.

        Provide a paginated version of :meth:`list_findings`, returning all items.

        :param page_limit: Limit the number of findings returned. Must be <= 1000.
        :type page_limit: int, optional
        :param snapshot_timestamp: Return findings for a given snapshot of time (Unix ms).
        :type snapshot_timestamp: int, optional
        :param page_cursor: Return the next page of findings pointed to by the cursor.
        :type page_cursor: str, optional
        :param filter_tags: Return findings that have these associated tags (repeatable).
        :type filter_tags: str, optional
        :param filter_evaluation_changed_at: Return findings that have changed from pass to fail or vice versa on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_evaluation_changed_at: str, optional
        :param filter_muted: Set to ``true`` to return findings that are muted. Set to ``false`` to return unmuted findings.
        :type filter_muted: bool, optional
        :param filter_rule_id: Return findings for the specified rule ID.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Return findings for the specified rule.
        :type filter_rule_name: str, optional
        :param filter_resource_type: Return only findings for the specified resource type.
        :type filter_resource_type: str, optional
        :param filter_resource_id: Return only findings for the specified resource id.
        :type filter_resource_id: str, optional
        :param filter_discovery_timestamp: Return findings that were found on a specified date (Unix ms) or date range (using comparison operators).
        :type filter_discovery_timestamp: str, optional
        :param filter_evaluation: Return only ``pass`` or ``fail`` findings.
        :type filter_evaluation: FindingEvaluation, optional
        :param filter_status: Return only findings with the specified status.
        :type filter_status: FindingStatus, optional
        :param filter_vulnerability_type: Return findings that match the selected vulnerability types (repeatable).
        :type filter_vulnerability_type: [FindingVulnerabilityType], optional
        :param detailed_findings: Return additional fields for some findings.
        :type detailed_findings: bool, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[Finding]
        """
        kwargs: Dict[str, Any] = {}
        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if snapshot_timestamp is not unset:
            kwargs["snapshot_timestamp"] = snapshot_timestamp

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_evaluation_changed_at is not unset:
            kwargs["filter_evaluation_changed_at"] = filter_evaluation_changed_at

        if filter_muted is not unset:
            kwargs["filter_muted"] = filter_muted

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_resource_type is not unset:
            kwargs["filter_resource_type"] = filter_resource_type

        if filter_resource_id is not unset:
            kwargs["filter_resource_id"] = filter_resource_id

        if filter_discovery_timestamp is not unset:
            kwargs["filter_discovery_timestamp"] = filter_discovery_timestamp

        if filter_evaluation is not unset:
            kwargs["filter_evaluation"] = filter_evaluation

        if filter_status is not unset:
            kwargs["filter_status"] = filter_status

        if filter_vulnerability_type is not unset:
            kwargs["filter_vulnerability_type"] = filter_vulnerability_type

        if detailed_findings is not unset:
            kwargs["detailed_findings"] = detailed_findings

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 100)
        endpoint = self._list_findings_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.cursor",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_security_findings(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        sort: Union[SecurityFindingsSort, UnsetType] = unset,
    ) -> ListSecurityFindingsResponse:
        """List security findings.

        Get a list of security findings that match a search query. `See the schema for security findings <https://docs.datadoghq.com/security/guide/findings-schema/>`_.

        This endpoint takes the query, sort, and pagination as URL query parameters. ``SearchSecurityFindings`` ( ``POST /api/v2/security/findings/search`` ) accepts the same parameters in a JSON request body and returns the same results, so pick by how you want to send them. Use this endpoint when the query fits easily in a URL. To send the query in a JSON body without URL encoding, use ``SearchSecurityFindings`` instead. A ``meta.page.after`` cursor from either endpoint works on the other.

        Use this endpoint rather than ``ListFindings`` ( ``GET /api/v2/posture_management/findings`` ), which uses the legacy security findings data model and is planned for deprecation.

        **Query Syntax**

        This endpoint uses the logs query syntax. Findings attributes (living in the attributes.attributes. namespace) are prefixed by @ when queried. Tags are queried without a prefix.

        Example: ``@severity:(critical OR high) @status:open team:platform``

        :param filter_query: The search query following log search syntax.
        :type filter_query: str, optional
        :param page_cursor: Get the next page of results with a cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of findings in the response.
        :type page_limit: int, optional
        :param sort: Sorts by @detection_changed_at.
        :type sort: SecurityFindingsSort, optional
        :rtype: ListSecurityFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_security_findings_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_with_pagination(
        self,
        *,
        filter_query: Union[str, UnsetType] = unset,
        page_cursor: Union[str, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        sort: Union[SecurityFindingsSort, UnsetType] = unset,
    ) -> collections.abc.Iterable[SecurityFindingsData]:
        """List security findings.

        Provide a paginated version of :meth:`list_security_findings`, returning all items.

        :param filter_query: The search query following log search syntax.
        :type filter_query: str, optional
        :param page_cursor: Get the next page of results with a cursor provided in the previous query.
        :type page_cursor: str, optional
        :param page_limit: The maximum number of findings in the response.
        :type page_limit: int, optional
        :param sort: Sorts by @detection_changed_at.
        :type sort: SecurityFindingsSort, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityFindingsData]
        """
        kwargs: Dict[str, Any] = {}
        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if page_cursor is not unset:
            kwargs["page_cursor"] = page_cursor

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if sort is not unset:
            kwargs["sort"] = sort

        local_page_size = get_attribute_from_path(kwargs, "page_limit", 10)
        endpoint = self._list_security_findings_endpoint
        set_attribute_from_path(kwargs, "page_limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "page_cursor",
            "cursor_path": "meta.page.after",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_security_findings_automation_default_inbox_rules(
        self,
    ) -> DefaultInboxRulesResponse:
        """Get all default inbox rules.

        Get all default inbox rules for the current organization.
        Datadog manages default inbox rules. Their name, rule, and action are
        read-only, and each organization can change only whether they are enabled.

        :rtype: DefaultInboxRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_security_findings_automation_default_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_due_date_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> DueDateRulesResponse:
        """Get all due date rules.

        Get all due date rules for the current organization.
        A due date rule sets a remediation due date on the findings that match its ``rule`` : a number of
        days per severity, counted from ``action.due_from`` (when the finding was first seen, or when a
        fix became available).
        The response lists rules in evaluation order: Datadog checks each finding against the due date
        rules in this order and applies the first one that matches. A rule only matches findings whose
        severity is listed in its ``action.due_days_per_severity``. To change the order, use
        ``ReorderSecurityFindingsAutomationDueDateRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: DueDateRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_due_date_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_inbox_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> InboxRulesResponse:
        """Get all inbox rules.

        Get all inbox rules for the current organization.
        An inbox rule adds the findings that match its ``rule`` to the Security Inbox. This list
        doesn't include the default inbox rules that Datadog manages. To get those, use
        ``ListSecurityFindingsAutomationDefaultInboxRules``.
        The response lists rules in evaluation order: Datadog checks each finding against the inbox
        rules in this order and applies the first one that matches. Datadog checks the default inbox rules
        before these rules. To change the order, use ``ReorderSecurityFindingsAutomationInboxRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: InboxRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_mute_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> MuteRulesResponse:
        """Get all mute rules.

        Get all mute rules for the current organization.
        A mute rule automatically mutes new and existing findings that match its ``rule`` (finding types and query),
        using the reason in its ``action``. To mute or unmute specific findings by ID as a one-time action,
        use ``MuteSecurityFindings`` instead.
        The response lists rules in evaluation order: Datadog checks each finding against the mute
        rules in this order and applies the first one that matches. To change the order, use
        ``ReorderSecurityFindingsAutomationMuteRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: MuteRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_mute_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_severity_modifier_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> SeverityModifierRulesResponse:
        """Get all severity modifier rules.

        Get all severity modifier rules for the current organization.
        A severity modifier rule changes the severity of the findings that match its ``rule`` : it either
        sets a fixed severity or shifts it up or down by one rank. Severity modifier rules run before
        mute, due date, inbox, and ticket creation rules, so those rules see the modified severity.
        To override the severity of specific findings by ID, use ``UpdateFindingsSeverity`` instead.
        The response lists rules in evaluation order: Datadog checks each finding against the severity modifier
        rules in this order and applies the first one that would change the severity of the finding.
        To change the order, use
        ``ReorderSecurityFindingsAutomationSeverityModifierRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: SeverityModifierRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_severity_modifier_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_automation_ticket_creation_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> TicketCreationRulesResponse:
        """Get all ticket creation rules.

        Get all ticket creation rules for the current organization.
        A ticket creation rule automatically creates tickets for new findings that match its ``rule`` ,
        in Jira, Linear, or Datadog Work Management ( ``action.target`` ; formerly Case Management), up to
        ``action.max_tickets_per_day``.
        Each returned rule includes its scope ( ``rule`` ), its target project, assignee, and ticket
        fields ( ``action`` ), and ``action.auto_disabled_reason`` when Datadog disabled the rule after a
        ticketing integration error.
        The response lists rules in evaluation order: Datadog checks each finding against the ticket creation
        rules in this order and applies the first one that matches. To change the order, use
        ``ReorderSecurityFindingsAutomationTicketCreationRules``.

        :param page_size: The number of rules per page. Maximum is 1,000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: TicketCreationRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_automation_ticket_creation_rules_endpoint.call_with_http_info(**kwargs)

    def list_security_findings_notification_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> FindingNotificationRuleListResponse:
        """Get all findings notification rules.

        Returns the list of notification rules for security findings. Invalid ``page[number]`` or ``page[size]`` values return a 400.

        :param page_size: The number of notification rules per page. Maximum is 1000.
        :type page_size: int, optional
        :param page_number: The page number to return, starting at 0.
        :type page_number: int, optional
        :rtype: FindingNotificationRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_security_findings_notification_rules_endpoint.call_with_http_info(**kwargs)

    def mute_security_findings(
        self,
        body: MuteFindingsRequest,
    ) -> MuteFindingsResponse:
        """Mute or unmute security findings.

        Mute or unmute security findings.
        Mute security findings that you want to ignore, such as false positives, accepted risks, or findings with a pending fix. Datadog issue explorers hide muted findings by default, and muted misconfigurations no longer count toward the posture score. Datadog automatically unmutes findings when their ``expire_at`` date passes. To unmute them earlier, set ``is_muted`` to ``false``.
        You can mute or unmute up to 100 security findings per request. The request body must include ``is_muted`` and ``reason`` attributes. The allowed reasons depend on whether the finding is being muted or unmuted:

        * To mute a finding: ``PENDING_FIX`` , ``FALSE_POSITIVE`` , ``OTHER`` , ``NO_FIX`` , ``DUPLICATE`` , ``RISK_ACCEPTED``.
        * To unmute a finding: ``NO_PENDING_FIX`` , ``HUMAN_ERROR`` , ``NO_LONGER_ACCEPTED_RISK`` , ``OTHER``.

        :type body: MuteFindingsRequest
        :rtype: MuteFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._mute_security_findings_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_due_date_rules(
        self,
        body: DueDateRuleReorderRequest,
    ) -> DueDateRuleReorderResponse:
        """Reorder due date rules.

        Set the order in which due date rules are evaluated for the current organization.
        Datadog checks each finding against the due date rules in this order and applies only the first rule that matches.
        A rule only matches findings whose severity is listed in its ``action.due_days_per_severity``.
        The first item in ``data`` is evaluated first.
        ``data`` must list every due date rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationDueDateRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the evaluation order.

        :type body: DueDateRuleReorderRequest
        :rtype: DueDateRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_due_date_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_inbox_rules(
        self,
        body: InboxRuleReorderRequest,
    ) -> InboxRuleReorderResponse:
        """Reorder inbox rules.

        Set the order in which inbox rules are evaluated for the current organization.
        Datadog checks each finding against the inbox rules in this order and applies only the first rule that matches.
        Datadog checks the default inbox rules ( ``ListSecurityFindingsAutomationDefaultInboxRules`` ) before these rules.
        The first item in ``data`` is evaluated first.
        ``data`` must list every inbox rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationInboxRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the evaluation order.

        :type body: InboxRuleReorderRequest
        :rtype: InboxRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_inbox_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_mute_rules(
        self,
        body: MuteRuleReorderRequest,
    ) -> MuteRuleReorderResponse:
        """Reorder mute rules.

        Set the order in which mute rules are evaluated for the current organization.
        Datadog checks each finding against the mute rules in this order and applies only the first rule that matches.
        The first item in ``data`` is evaluated first.
        ``data`` must list every mute rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationMuteRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: MuteRuleReorderRequest
        :rtype: MuteRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_mute_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_severity_modifier_rules(
        self,
        body: SeverityModifierRuleReorderRequest,
    ) -> SeverityModifierRuleReorderResponse:
        """Reorder severity modifier rules.

        Set the order in which severity modifier rules are evaluated for the current organization.
        Datadog checks each finding against the severity modifier rules in this order and applies only
        the first rule that would change the severity of the finding.
        The first item in ``data`` is evaluated first.
        ``data`` must list every severity modifier rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationSeverityModifierRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: SeverityModifierRuleReorderRequest
        :rtype: SeverityModifierRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_severity_modifier_rules_endpoint.call_with_http_info(**kwargs)

    def reorder_security_findings_automation_ticket_creation_rules(
        self,
        body: TicketCreationRuleReorderRequest,
    ) -> TicketCreationRuleReorderResponse:
        """Reorder ticket creation rules.

        Set the order in which ticket creation rules are evaluated for the current organization.
        Datadog checks each finding against the ticket creation rules in this order and applies only the first rule that matches.
        The first item in ``data`` is evaluated first.
        ``data`` must list every ticket creation rule exactly once, using the IDs that
        ``ListSecurityFindingsAutomationTicketCreationRules`` returns. If a rule is missing, unknown, or listed twice, the
        request fails with a ``422`` error and the order doesn't change. Datadog adds rules created later
        to the end of the order.

        :type body: TicketCreationRuleReorderRequest
        :rtype: TicketCreationRuleReorderResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._reorder_security_findings_automation_ticket_creation_rules_endpoint.call_with_http_info(**kwargs)

    def search_security_findings(
        self,
        body: SecurityFindingsSearchRequest,
    ) -> ListSecurityFindingsResponse:
        """Search security findings.

        Get a list of security findings that match a search query. `See the schema for security findings <https://docs.datadoghq.com/security/guide/findings-schema/>`_.

        This endpoint takes the query, sort, and pagination in a JSON request body. ``ListSecurityFindings`` ( ``GET /api/v2/security/findings`` ) accepts the same parameters as URL query parameters and returns the same results, so pick by how you want to send them. Use this endpoint to send the query without URL encoding, for example when it has many quotes, parentheses, or spaces. To get the next page, send ``meta.page.after`` as ``data.attributes.page.cursor`` in the request body. The ``links.next`` URL always points to ``ListSecurityFindings`` , with the query in the URL.

        Use this endpoint rather than ``ListFindings`` ( ``GET /api/v2/posture_management/findings`` ), which uses the legacy security findings data model and is planned for deprecation.

        **Query Syntax**

        The API uses the logs query syntax. Findings attributes (living in the attributes.attributes. namespace) are prefixed by @ when queried. Tags are queried without a prefix.

        Example: ``@severity:(critical OR high) @status:open team:platform``

        :type body: SecurityFindingsSearchRequest
        :rtype: ListSecurityFindingsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._search_security_findings_endpoint.call_with_http_info(**kwargs)

    def search_security_findings_with_pagination(
        self,
        body: SecurityFindingsSearchRequest,
    ) -> collections.abc.Iterable[SecurityFindingsData]:
        """Search security findings.

        Provide a paginated version of :meth:`search_security_findings`, returning all items.

        :type body: SecurityFindingsSearchRequest

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[SecurityFindingsData]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.data.attributes.page.limit", 10)
        endpoint = self._search_security_findings_endpoint
        set_attribute_from_path(kwargs, "body.data.attributes.page.limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "body.data.attributes.page.cursor",
            "cursor_path": "meta.page.after",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def send_security_findings_notification_preview(
        self,
        body: PreviewFindingNotificationRuleRequest,
    ) -> FindingNotificationPreviewResponse:
        """Send a findings notification preview.

        Send a test notification for an unsaved notification rule, to check that its targets are configured correctly. No rule is saved. Trial organizations can't use email address targets: the request returns 400. For dynamic routing, the test notification is sent to the fallback target. The response has one preview result per finding type in the rule. ``success`` means a matching finding was found and the test notification was queued. ``default`` means no matching finding was found and a placeholder test notification was queued instead. ``error`` means the test notification couldn't be built or queued. A queued notification can still fail to reach its target later, for example when the target's integration isn't configured, and the response doesn't report it.

        :type body: PreviewFindingNotificationRuleRequest
        :rtype: FindingNotificationPreviewResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._send_security_findings_notification_preview_endpoint.call_with_http_info(**kwargs)

    def update_findings_assignee(
        self,
        body: AssigneeRequest,
    ) -> AssigneeResponse:
        """Assign or unassign security findings.

        Assign or unassign security findings.
        You can assign up to 100 security findings per request. Set ``assignee_id`` to the unique identifier of the Datadog user you want to assign the findings to. Omit ``assignee_id`` (or set it to ``null`` ) to unassign the findings. Per-finding warnings and failures are returned in the response ``meta`` object.

        :type body: AssigneeRequest
        :rtype: AssigneeResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_findings_assignee_endpoint.call_with_http_info(**kwargs)

    def update_findings_severity(
        self,
        body: SeverityOverrideRequest,
    ) -> SeverityOverrideResponse:
        """Override the severity of security findings.

        Set or clear the manual severity override of security findings.

        You can update up to 100 security findings per request.
        Use the ``set`` action with a ``value`` to apply a manual severity override.
        The allowed values are ``critical`` , ``high`` , ``medium`` , ``low`` , and ``info``.
        ``value`` is required for ``set`` and must be omitted for ``clear``.
        The ``info`` value sets the lowest severity the finding type allows.
        Use the ``clear`` action to remove a manual severity override.
        ``clear`` does not remove a severity set by an automation rule.
        The optional ``description`` is accepted with both actions and has a limit of 280 characters.

        Auto-closed findings are excluded.
        Findings whose severity was set by an automation rule are skipped and listed in the response ``meta.warnings``.
        If every finding is skipped this way, the request fails with a ``400`` error.
        Findings that cannot be found are skipped without a warning.
        The request fails with a ``404`` error only if none of the findings can be found.

        :type body: SeverityOverrideRequest
        :rtype: SeverityOverrideResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_findings_severity_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_due_date_rule(
        self,
        rule_id: UUID,
        body: DueDateRuleUpdateRequest,
    ) -> DueDateRuleResponse:
        """Update a due date rule.

        Update a due date rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the due date rule, as returned by ``ListSecurityFindingsAutomationDueDateRules`` or ``CreateSecurityFindingsAutomationDueDateRule``.
        :type rule_id: UUID
        :type body: DueDateRuleUpdateRequest
        :rtype: DueDateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_due_date_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_inbox_rule(
        self,
        rule_id: UUID,
        body: InboxRuleUpdateRequest,
    ) -> InboxRuleResponse:
        """Update an inbox rule.

        Update an inbox rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the inbox rule, as returned by ``ListSecurityFindingsAutomationInboxRules`` or ``CreateSecurityFindingsAutomationInboxRule``.
        :type rule_id: UUID
        :type body: InboxRuleUpdateRequest
        :rtype: InboxRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_inbox_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_mute_rule(
        self,
        rule_id: UUID,
        body: MuteRuleUpdateRequest,
    ) -> MuteRuleResponse:
        """Update a mute rule.

        Update a mute rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the mute rule, as returned by ``ListSecurityFindingsAutomationMuteRules`` or ``CreateSecurityFindingsAutomationMuteRule``.
        :type rule_id: UUID
        :type body: MuteRuleUpdateRequest
        :rtype: MuteRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_mute_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_severity_modifier_rule(
        self,
        rule_id: UUID,
        body: SeverityModifierRuleUpdateRequest,
    ) -> SeverityModifierRuleResponse:
        """Update a severity modifier rule.

        Update a severity modifier rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.

        :param rule_id: The ID of the severity modifier rule, as returned by ``ListSecurityFindingsAutomationSeverityModifierRules`` or ``CreateSecurityFindingsAutomationSeverityModifierRule``.
        :type rule_id: UUID
        :type body: SeverityModifierRuleUpdateRequest
        :rtype: SeverityModifierRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_severity_modifier_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_automation_ticket_creation_rule(
        self,
        rule_id: UUID,
        body: TicketCreationRuleUpdateRequest,
    ) -> TicketCreationRuleResponse:
        """Update a ticket creation rule.

        Update a ticket creation rule by ID.
        This request replaces the whole rule. Send every attribute you want to keep, because the API clears
        optional fields you omit and saves an omitted ``enabled`` as ``false``. The rule keeps its ID and
        its position in the evaluation order.
        To re-enable a rule that Datadog disabled after a ticketing integration error, update it.
        Updating a rule clears ``action.auto_disabled_reason``.

        :param rule_id: The ID of the ticket creation rule, as returned by ``ListSecurityFindingsAutomationTicketCreationRules`` or ``CreateSecurityFindingsAutomationTicketCreationRule``.
        :type rule_id: UUID
        :type body: TicketCreationRuleUpdateRequest
        :rtype: TicketCreationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_security_findings_automation_ticket_creation_rule_endpoint.call_with_http_info(**kwargs)

    def update_security_findings_notification_rule(
        self,
        notification_rule_id: str,
        body: UpdateFindingNotificationRuleRequest,
    ) -> FindingNotificationRuleResponse:
        """Update a findings notification rule.

        Update a notification rule for security findings by replacing all of its attributes. Rule names must be unique in the organization (case-insensitive); a duplicate name returns 409. Trial organizations can't use email address targets: the request returns 400.

        :param notification_rule_id: The ID of the notification rule, as returned in ``data[].id`` by ``ListSecurityFindingsNotificationRules`` or ``CreateSecurityFindingsNotificationRule``.
        :type notification_rule_id: str
        :type body: UpdateFindingNotificationRuleRequest
        :rtype: FindingNotificationRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["notification_rule_id"] = notification_rule_id

        kwargs["body"] = body

        return self._update_security_findings_notification_rule_endpoint.call_with_http_info(**kwargs)
