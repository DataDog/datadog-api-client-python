# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, Union
import warnings

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    datetime,
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.configuration_policies_response import ConfigurationPoliciesResponse
from datadog_api_client.v2.model.configuration_policy_response import ConfigurationPolicyResponse
from datadog_api_client.v2.model.configuration_policy_create_request import ConfigurationPolicyCreateRequest
from datadog_api_client.v2.model.configuration_policy_validation_response import ConfigurationPolicyValidationResponse
from datadog_api_client.v2.model.configuration_policy_validation_request import ConfigurationPolicyValidationRequest
from datadog_api_client.v2.model.configuration_policy_update_request import ConfigurationPolicyUpdateRequest
from datadog_api_client.v2.model.configuration_policy_violation_groups_response import (
    ConfigurationPolicyViolationGroupsResponse,
)
from datadog_api_client.v2.model.configuration_policy_violation_group_by import ConfigurationPolicyViolationGroupBy
from datadog_api_client.v2.model.escalation_policies import EscalationPolicies
from datadog_api_client.v2.model.escalation_policy_list_item import EscalationPolicyListItem
from datadog_api_client.v2.model.escalation_policy import EscalationPolicy
from datadog_api_client.v2.model.escalation_policy_create_request import EscalationPolicyCreateRequest
from datadog_api_client.v2.model.escalation_policy_update_request import EscalationPolicyUpdateRequest
from datadog_api_client.v2.model.on_call_pages_response import OnCallPagesResponse
from datadog_api_client.v2.model.on_call_pages_sort import OnCallPagesSort
from datadog_api_client.v2.model.on_call_page_data import OnCallPageData
from datadog_api_client.v2.model.on_call_page_response import OnCallPageResponse
from datadog_api_client.v2.model.create_on_call_page_comment_request import CreateOnCallPageCommentRequest
from datadog_api_client.v2.model.schedules import Schedules
from datadog_api_client.v2.model.schedule_list_item import ScheduleListItem
from datadog_api_client.v2.model.schedule import Schedule
from datadog_api_client.v2.model.schedule_create_request import ScheduleCreateRequest
from datadog_api_client.v2.model.schedule_update_request import ScheduleUpdateRequest
from datadog_api_client.v2.model.shift import Shift
from datadog_api_client.v2.model.overrides import Overrides
from datadog_api_client.v2.model.override_data import OverrideData
from datadog_api_client.v2.model.override_create_response import OverrideCreateResponse
from datadog_api_client.v2.model.create_overrides_request import CreateOverridesRequest
from datadog_api_client.v2.model.schedule_on_call_responders import ScheduleOnCallResponders
from datadog_api_client.v2.model.on_call_teams_response import OnCallTeamsResponse
from datadog_api_client.v2.model.on_call_team_response import OnCallTeamResponse
from datadog_api_client.v2.model.team_on_call_responders import TeamOnCallResponders
from datadog_api_client.v2.model.team_routing_rules import TeamRoutingRules
from datadog_api_client.v2.model.team_routing_rules_request import TeamRoutingRulesRequest
from datadog_api_client.v2.model.user_configuration_policies_response import UserConfigurationPoliciesResponse
from datadog_api_client.v2.model.list_notification_channels_response import ListNotificationChannelsResponse
from datadog_api_client.v2.model.notification_channel import NotificationChannel
from datadog_api_client.v2.model.create_user_notification_channel_request import CreateUserNotificationChannelRequest
from datadog_api_client.v2.model.list_on_call_notification_rules_response import ListOnCallNotificationRulesResponse
from datadog_api_client.v2.model.on_call_notification_rule import OnCallNotificationRule
from datadog_api_client.v2.model.create_on_call_notification_rule_request import CreateOnCallNotificationRuleRequest
from datadog_api_client.v2.model.update_on_call_notification_rule_request import UpdateOnCallNotificationRuleRequest


class OnCallApi:
    """
    Configure your `Datadog On-Call <https://docs.datadoghq.com/service_management/on-call/>`_
    directly through the Datadog API.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_on_call_configuration_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies",
                "operation_id": "create_on_call_configuration_policy",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ConfigurationPolicyCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_on_call_escalation_policy_endpoint = _Endpoint(
            settings={
                "response_type": (EscalationPolicy,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/escalation-policies",
                "operation_id": "create_on_call_escalation_policy",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (EscalationPolicyCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_on_call_page_comment_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}/comments",
                "operation_id": "create_on_call_page_comment",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "page_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateOnCallPageCommentRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_on_call_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (Schedule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules",
                "operation_id": "create_on_call_schedule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ScheduleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_schedule_overrides_endpoint = _Endpoint(
            settings={
                "response_type": (OverrideCreateResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}/overrides",
                "operation_id": "create_schedule_overrides",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateOverridesRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_user_notification_channel_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationChannel,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-channels",
                "operation_id": "create_user_notification_channel",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateUserNotificationChannelRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_user_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallNotificationRule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-rules",
                "operation_id": "create_user_notification_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CreateOnCallNotificationRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_on_call_configuration_policy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies/{policy_id}",
                "operation_id": "delete_on_call_configuration_policy",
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

        self._delete_on_call_escalation_policy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/escalation-policies/{policy_id}",
                "operation_id": "delete_on_call_escalation_policy",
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

        self._delete_on_call_schedule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}",
                "operation_id": "delete_on_call_schedule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_schedule_override_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}/overrides/{override_id}",
                "operation_id": "delete_schedule_override",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "override_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "override_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_user_notification_channel_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-channels/{channel_id}",
                "operation_id": "delete_user_notification_channel",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "channel_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "channel_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_user_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-rules/{rule_id}",
                "operation_id": "delete_user_notification_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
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

        self._get_on_call_configuration_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies/{policy_id}",
                "operation_id": "get_on_call_configuration_policy",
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
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_on_call_escalation_policy_endpoint = _Endpoint(
            settings={
                "response_type": (EscalationPolicy,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/escalation-policies/{policy_id}",
                "operation_id": "get_on_call_escalation_policy",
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
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_on_call_page_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallPageResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages/{page_id}",
                "operation_id": "get_on_call_page",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "page_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_on_call_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (Schedule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}",
                "operation_id": "get_on_call_schedule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_on_call_team_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallTeamResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/teams/{team_id}",
                "operation_id": "get_on_call_team",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "team_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "team_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_on_call_team_routing_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TeamRoutingRules,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/teams/{team_id}/routing-rules",
                "operation_id": "get_on_call_team_routing_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "team_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "team_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_schedule_on_call_responders_endpoint = _Endpoint(
            settings={
                "response_type": (ScheduleOnCallResponders,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}/responders",
                "operation_id": "get_schedule_on_call_responders",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "filter_position": {
                    "openapi_types": (str,),
                    "attribute": "filter[position]",
                    "location": "query",
                },
                "filter_at_ts": {
                    "openapi_types": (str,),
                    "attribute": "filter[at_ts]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_schedule_on_call_user_endpoint = _Endpoint(
            settings={
                "response_type": (Shift,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}/on-call",
                "operation_id": "get_schedule_on_call_user",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "filter_at_ts": {
                    "openapi_types": (str,),
                    "attribute": "filter[at_ts]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_team_on_call_users_endpoint = _Endpoint(
            settings={
                "response_type": (TeamOnCallResponders,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/teams/{team_id}/on-call",
                "operation_id": "get_team_on_call_users",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "team_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "team_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_user_notification_channel_endpoint = _Endpoint(
            settings={
                "response_type": (NotificationChannel,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-channels/{channel_id}",
                "operation_id": "get_user_notification_channel",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "channel_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "channel_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_user_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallNotificationRule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-rules/{rule_id}",
                "operation_id": "get_user_notification_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_configuration_policies_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPoliciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies",
                "operation_id": "list_on_call_configuration_policies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_configuration_policy_violations_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPolicyViolationGroupsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies/{policy_id}/violations",
                "operation_id": "list_on_call_configuration_policy_violations",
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
                "group_by": {
                    "openapi_types": (ConfigurationPolicyViolationGroupBy,),
                    "attribute": "group_by",
                    "location": "query",
                },
                "filter_team_ids": {
                    "openapi_types": (str,),
                    "attribute": "filter[team_ids]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 200,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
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

        self._list_on_call_escalation_policies_endpoint = _Endpoint(
            settings={
                "response_type": (EscalationPolicies,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/escalation-policies",
                "operation_id": "list_on_call_escalation_policies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 50,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_team_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[team_id]",
                    "location": "query",
                },
                "filter_user_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[user_id]",
                    "location": "query",
                },
                "filter_schedule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[schedule_id]",
                    "location": "query",
                },
                "filter_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags]",
                    "location": "query",
                },
                "filter_tags_any": {
                    "openapi_types": (str,),
                    "attribute": "filter[tags_any]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_pages_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallPagesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/pages",
                "operation_id": "list_on_call_pages",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 1000,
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
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (OnCallPagesSort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_schedules_endpoint = _Endpoint(
            settings={
                "response_type": (Schedules,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules",
                "operation_id": "list_on_call_schedules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
                    "openapi_types": (int,),
                    "attribute": "page[number]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_teams_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallTeamsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/teams",
                "operation_id": "list_on_call_teams",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={},
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_user_configuration_policies_endpoint = _Endpoint(
            settings={
                "response_type": (UserConfigurationPoliciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/configuration-policies",
                "operation_id": "list_on_call_user_configuration_policies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_on_call_user_configuration_policy_violations_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPoliciesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/configuration-policies/violations",
                "operation_id": "list_on_call_user_configuration_policy_violations",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_schedule_overrides_endpoint = _Endpoint(
            settings={
                "response_type": (Overrides,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}/overrides",
                "operation_id": "list_schedule_overrides",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "filter_start": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "filter[start]",
                    "location": "query",
                },
                "filter_end": {
                    "required": True,
                    "openapi_types": (datetime,),
                    "attribute": "filter[end]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 50,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_number": {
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

        self._list_user_notification_channels_endpoint = _Endpoint(
            settings={
                "response_type": (ListNotificationChannelsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-channels",
                "operation_id": "list_user_notification_channels",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_user_notification_rules_endpoint = _Endpoint(
            settings={
                "response_type": (ListOnCallNotificationRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-rules",
                "operation_id": "list_user_notification_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._set_on_call_team_routing_rules_endpoint = _Endpoint(
            settings={
                "response_type": (TeamRoutingRules,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/teams/{team_id}/routing-rules",
                "operation_id": "set_on_call_team_routing_rules",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "team_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "team_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (TeamRoutingRulesRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_on_call_configuration_policy_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies/{policy_id}",
                "operation_id": "update_on_call_configuration_policy",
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
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ConfigurationPolicyUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_on_call_escalation_policy_endpoint = _Endpoint(
            settings={
                "response_type": (EscalationPolicy,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/escalation-policies/{policy_id}",
                "operation_id": "update_on_call_escalation_policy",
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
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (EscalationPolicyUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_on_call_schedule_endpoint = _Endpoint(
            settings={
                "response_type": (Schedule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/schedules/{schedule_id}",
                "operation_id": "update_on_call_schedule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "schedule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "schedule_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ScheduleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_user_notification_rule_endpoint = _Endpoint(
            settings={
                "response_type": (OnCallNotificationRule,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/users/{user_id}/notification-rules/{rule_id}",
                "operation_id": "update_user_notification_rule",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "user_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "user_id",
                    "location": "path",
                },
                "rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "rule_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateOnCallNotificationRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._validate_on_call_configuration_policies_endpoint = _Endpoint(
            settings={
                "response_type": (ConfigurationPolicyValidationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/on-call/configuration-policies/validate",
                "operation_id": "validate_on_call_configuration_policies",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (ConfigurationPolicyValidationRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_on_call_configuration_policy(
        self,
        body: ConfigurationPolicyCreateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPolicyResponse:
        """Create an On-Call configuration policy.

        Create a configuration policy. Responders on the policy's teams, or on every team with routing rules when no teams are set, must keep a notification rule that satisfies the policy's scope.
        Returns ``400`` when the organization has reached its configuration policy limit.

        :type body: ConfigurationPolicyCreateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_on_call_configuration_policy_endpoint.call_with_http_info(**kwargs)

    def create_on_call_escalation_policy(
        self,
        body: EscalationPolicyCreateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> EscalationPolicy:
        """Create On-Call escalation policy.

        Create a new On-Call escalation policy

        :type body: EscalationPolicyCreateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``steps`` , ``steps.targets``.
        :type include: str, optional
        :rtype: EscalationPolicy
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_on_call_escalation_policy_endpoint.call_with_http_info(**kwargs)

    def create_on_call_page_comment(
        self,
        page_id: str,
        body: CreateOnCallPageCommentRequest,
    ) -> None:
        """Create On-Call Page comment.

        Add a comment to the timeline of an On-Call Page.

        :param page_id: The ID of the Page, or its key.
        :type page_id: str
        :type body: CreateOnCallPageCommentRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        kwargs["body"] = body

        return self._create_on_call_page_comment_endpoint.call_with_http_info(**kwargs)

    def create_on_call_schedule(
        self,
        body: ScheduleCreateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Schedule:
        """Create On-Call schedule.

        Create a new On-Call schedule

        :type body: ScheduleCreateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``layers`` , ``layers.members`` , ``layers.members.user``.
        :type include: str, optional
        :rtype: Schedule
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_on_call_schedule_endpoint.call_with_http_info(**kwargs)

    def create_schedule_overrides(
        self,
        schedule_id: str,
        body: CreateOverridesRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> OverrideCreateResponse:
        """Create On-Call schedule overrides.

        Create one or more overrides for the specified On-Call schedule.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :type body: CreateOverridesRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``user`` , ``overridden_user`` , ``user.color``.
        :type include: str, optional
        :rtype: OverrideCreateResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["schedule_id"] = schedule_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._create_schedule_overrides_endpoint.call_with_http_info(**kwargs)

    def create_user_notification_channel(
        self,
        user_id: str,
        body: CreateUserNotificationChannelRequest,
    ) -> NotificationChannel:
        """Create an On-Call notification channel for a user.

        Create a new notification channel for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :type body: CreateUserNotificationChannelRequest
        :rtype: NotificationChannel
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["body"] = body

        return self._create_user_notification_channel_endpoint.call_with_http_info(**kwargs)

    def create_user_notification_rule(
        self,
        user_id: str,
        body: CreateOnCallNotificationRuleRequest,
    ) -> OnCallNotificationRule:
        """Create an On-Call notification rule for a user.

        Create a new notification rule for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :type body: CreateOnCallNotificationRuleRequest
        :rtype: OnCallNotificationRule
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["body"] = body

        return self._create_user_notification_rule_endpoint.call_with_http_info(**kwargs)

    def delete_on_call_configuration_policy(
        self,
        policy_id: str,
    ) -> None:
        """Delete an On-Call configuration policy.

        Delete a configuration policy.

        :param policy_id: The configuration policy ID
        :type policy_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._delete_on_call_configuration_policy_endpoint.call_with_http_info(**kwargs)

    def delete_on_call_escalation_policy(
        self,
        policy_id: str,
    ) -> None:
        """Delete On-Call escalation policy.

        Delete an On-Call escalation policy

        :param policy_id: The ID of the escalation policy
        :type policy_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._delete_on_call_escalation_policy_endpoint.call_with_http_info(**kwargs)

    def delete_on_call_schedule(
        self,
        schedule_id: str,
    ) -> None:
        """Delete On-Call schedule.

        Delete an On-Call schedule

        :param schedule_id: The ID of the schedule
        :type schedule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["schedule_id"] = schedule_id

        return self._delete_on_call_schedule_endpoint.call_with_http_info(**kwargs)

    def delete_schedule_override(
        self,
        schedule_id: str,
        override_id: str,
    ) -> None:
        """Delete On-Call schedule override.

        Delete an override from the specified On-Call schedule.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :param override_id: The ID of the override.
        :type override_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["schedule_id"] = schedule_id

        kwargs["override_id"] = override_id

        return self._delete_schedule_override_endpoint.call_with_http_info(**kwargs)

    def delete_user_notification_channel(
        self,
        user_id: str,
        channel_id: str,
    ) -> None:
        """Delete an On-Call notification channel for a user.

        Delete a notification channel for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param channel_id: The channel ID
        :type channel_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["channel_id"] = channel_id

        return self._delete_user_notification_channel_endpoint.call_with_http_info(**kwargs)

    def delete_user_notification_rule(
        self,
        user_id: str,
        rule_id: str,
    ) -> None:
        """Delete an On-Call notification rule for a user.

        Delete a notification rule for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param rule_id: The rule ID
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["rule_id"] = rule_id

        return self._delete_user_notification_rule_endpoint.call_with_http_info(**kwargs)

    def get_on_call_configuration_policy(
        self,
        policy_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPolicyResponse:
        """Get an On-Call configuration policy.

        Get a configuration policy, with its compliance score as of its last evaluation.

        :param policy_id: The configuration policy ID
        :type policy_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_on_call_configuration_policy_endpoint.call_with_http_info(**kwargs)

    def get_on_call_escalation_policy(
        self,
        policy_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> EscalationPolicy:
        """Get On-Call escalation policy.

        Get an On-Call escalation policy

        :param policy_id: The ID of the escalation policy
        :type policy_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``steps`` , ``steps.targets``.
        :type include: str, optional
        :rtype: EscalationPolicy
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_on_call_escalation_policy_endpoint.call_with_http_info(**kwargs)

    def get_on_call_page(
        self,
        page_id: str,
    ) -> OnCallPageResponse:
        """Get On-Call Page.

        Get the details of an On-Call Page.

        :param page_id: The ID of the Page, or its key.
        :type page_id: str
        :rtype: OnCallPageResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["page_id"] = page_id

        return self._get_on_call_page_endpoint.call_with_http_info(**kwargs)

    def get_on_call_schedule(
        self,
        schedule_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Schedule:
        """Get On-Call schedule.

        Get an On-Call schedule

        :param schedule_id: The ID of the schedule
        :type schedule_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``layers`` , ``layers.members`` , ``layers.members.user``.
        :type include: str, optional
        :rtype: Schedule
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["schedule_id"] = schedule_id

        return self._get_on_call_schedule_endpoint.call_with_http_info(**kwargs)

    def get_on_call_team(
        self,
        team_id: str,
    ) -> OnCallTeamResponse:
        """Get On-Call team.

        Get a team that has On-Call configured. Returns ``404`` if the team doesn't exist or doesn't have On-Call configured.

        :param team_id: The team ID
        :type team_id: str
        :rtype: OnCallTeamResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["team_id"] = team_id

        return self._get_on_call_team_endpoint.call_with_http_info(**kwargs)

    def get_on_call_team_routing_rules(
        self,
        team_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> TeamRoutingRules:
        """Get On-Call team routing rules.

        Get a team's On-Call routing rules

        :param team_id: The team ID
        :type team_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``rules`` , ``rules.policy``.
        :type include: str, optional
        :rtype: TeamRoutingRules
        """
        kwargs: Dict[str, Any] = {}
        kwargs["team_id"] = team_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_on_call_team_routing_rules_endpoint.call_with_http_info(**kwargs)

    def get_schedule_on_call_responders(
        self,
        schedule_id: str,
        *,
        include: Union[str, UnsetType] = unset,
        filter_position: Union[str, UnsetType] = unset,
        filter_at_ts: Union[str, UnsetType] = unset,
    ) -> ScheduleOnCallResponders:
        """Get on-call responders for a schedule.

        Retrieves the on-call responders for the specified schedule, grouped by position (previous, current, next), at a given time. Supports schedules with multiple concurrent on-call responders at a position, by returning a list of shifts per position.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``schedule`` , ``responders`` , ``responders.shifts`` , ``responders.shifts.user``.
        :type include: str, optional
        :param filter_position: Comma-separated list of positions to retrieve. Allowed values: ``previous`` , ``current`` , ``next``. Defaults to ``current`` if omitted.
        :type filter_position: str, optional
        :param filter_at_ts: Retrieves the on-call responders at the given timestamp in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``. Defaults to the current time if omitted.
        :type filter_at_ts: str, optional
        :rtype: ScheduleOnCallResponders
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["schedule_id"] = schedule_id

        if filter_position is not unset:
            kwargs["filter_position"] = filter_position

        if filter_at_ts is not unset:
            kwargs["filter_at_ts"] = filter_at_ts

        return self._get_schedule_on_call_responders_endpoint.call_with_http_info(**kwargs)

    def get_schedule_on_call_user(
        self,
        schedule_id: str,
        *,
        include: Union[str, UnsetType] = unset,
        filter_at_ts: Union[str, UnsetType] = unset,
    ) -> Shift:
        """Get scheduled on-call user. **Deprecated**.

        Retrieves the user who is on-call for the specified schedule at a given time. This endpoint does not support schedules with multiple concurrent on-call responders at a position. Deprecated. Use ``Get on-call responders for a schedule`` instead.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :param include: Specifies related resources to include in the response as a comma-separated list. Allowed value: ``user``.
        :type include: str, optional
        :param filter_at_ts: Retrieves the on-call user at the given timestamp in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``. Defaults to the current time if omitted.
        :type filter_at_ts: str, optional
        :rtype: Shift
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["schedule_id"] = schedule_id

        if filter_at_ts is not unset:
            kwargs["filter_at_ts"] = filter_at_ts

        warnings.warn("get_schedule_on_call_user is deprecated", DeprecationWarning, stacklevel=2)
        return self._get_schedule_on_call_user_endpoint.call_with_http_info(**kwargs)

    def get_team_on_call_users(
        self,
        team_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> TeamOnCallResponders:
        """Get team on-call users.

        Get a team's on-call users at a given time

        :param team_id: The team ID
        :type team_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``responders`` , ``escalations`` , ``escalations.responders``.
        :type include: str, optional
        :rtype: TeamOnCallResponders
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["team_id"] = team_id

        return self._get_team_on_call_users_endpoint.call_with_http_info(**kwargs)

    def get_user_notification_channel(
        self,
        user_id: str,
        channel_id: str,
    ) -> NotificationChannel:
        """Get an On-Call notification channel for a user.

        Get a notification channel for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param channel_id: The channel ID
        :type channel_id: str
        :rtype: NotificationChannel
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["channel_id"] = channel_id

        return self._get_user_notification_channel_endpoint.call_with_http_info(**kwargs)

    def get_user_notification_rule(
        self,
        user_id: str,
        rule_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> OnCallNotificationRule:
        """Get an On-Call notification rule for a user.

        Get a notification rule for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param rule_id: The rule ID
        :type rule_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``channel``.
        :type include: str, optional
        :rtype: OnCallNotificationRule
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["rule_id"] = rule_id

        if include is not unset:
            kwargs["include"] = include

        return self._get_user_notification_rule_endpoint.call_with_http_info(**kwargs)

    def list_on_call_configuration_policies(
        self,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPoliciesResponse:
        """List On-Call configuration policies.

        List the configuration policies in the organization, with each policy's compliance score as of its last evaluation.
        Returns ``403`` until configuration policies are enabled for the organization.

        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPoliciesResponse
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        return self._list_on_call_configuration_policies_endpoint.call_with_http_info(**kwargs)

    def list_on_call_configuration_policy_violations(
        self,
        policy_id: str,
        *,
        group_by: Union[ConfigurationPolicyViolationGroupBy, UnsetType] = unset,
        filter_team_ids: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> ConfigurationPolicyViolationGroupsResponse:
        """List violations of an On-Call configuration policy.

        List the responders who don't comply with a configuration policy, grouped by user or by team, as of the policy's last evaluation.

        :param policy_id: The configuration policy ID
        :type policy_id: str
        :param group_by: How to group violations.
        :type group_by: ConfigurationPolicyViolationGroupBy, optional
        :param filter_team_ids: Comma-separated list of team IDs. Only violations for these teams are returned.
        :type filter_team_ids: str, optional
        :param page_size: Number of groups per page. Defaults to 50, maximum 200.
        :type page_size: int, optional
        :param page_number: Page number, starting at 0.
        :type page_number: int, optional
        :rtype: ConfigurationPolicyViolationGroupsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        if group_by is not unset:
            kwargs["group_by"] = group_by

        if filter_team_ids is not unset:
            kwargs["filter_team_ids"] = filter_team_ids

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_on_call_configuration_policy_violations_endpoint.call_with_http_info(**kwargs)

    def list_on_call_escalation_policies(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_team_id: Union[str, UnsetType] = unset,
        filter_user_id: Union[str, UnsetType] = unset,
        filter_schedule_id: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_tags_any: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> EscalationPolicies:
        """List On-Call escalation policies.

        Retrieve a paginated list of On-Call escalation policies, sorted by name.

        :param page_size: Number of escalation policies to return per page. The maximum allowed value is 50.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param filter_query: Search query to filter escalation policies. Supports free-text search on the policy name (case-insensitive) and structured filters on ``team.id`` and ``tags``. When set, ``filter[team_id]`` , ``filter[user_id]`` , and ``filter[schedule_id]`` are ignored. Can't be combined with ``filter[tags]`` or ``filter[tags_any]``.
        :type filter_query: str, optional
        :param filter_team_id: Comma-separated list of team IDs. Returns escalation policies that belong to any of these teams or have a step targeting any of them.
        :type filter_team_id: str, optional
        :param filter_user_id: Comma-separated list of user IDs. Returns escalation policies with a step targeting any of these users.
        :type filter_user_id: str, optional
        :param filter_schedule_id: Comma-separated list of schedule IDs. Returns escalation policies with a step targeting any of these schedules.
        :type filter_schedule_id: str, optional
        :param filter_tags: Comma-separated list of ``key:value`` tags. Returns escalation policies that have all of these tags.
        :type filter_tags: str, optional
        :param filter_tags_any: Comma-separated list of ``key:value`` tags. Returns escalation policies that have at least one of these tags.
        :type filter_tags_any: str, optional
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``steps`` , ``steps.targets`` , ``steps.targets.schedule`` , ``user.color``. ``user.color`` populates the ``color`` attribute of users included through ``steps.targets``.
        :type include: str, optional
        :rtype: EscalationPolicies
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_team_id is not unset:
            kwargs["filter_team_id"] = filter_team_id

        if filter_user_id is not unset:
            kwargs["filter_user_id"] = filter_user_id

        if filter_schedule_id is not unset:
            kwargs["filter_schedule_id"] = filter_schedule_id

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_tags_any is not unset:
            kwargs["filter_tags_any"] = filter_tags_any

        if include is not unset:
            kwargs["include"] = include

        return self._list_on_call_escalation_policies_endpoint.call_with_http_info(**kwargs)

    def list_on_call_escalation_policies_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        filter_team_id: Union[str, UnsetType] = unset,
        filter_user_id: Union[str, UnsetType] = unset,
        filter_schedule_id: Union[str, UnsetType] = unset,
        filter_tags: Union[str, UnsetType] = unset,
        filter_tags_any: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[EscalationPolicyListItem]:
        """List On-Call escalation policies.

        Provide a paginated version of :meth:`list_on_call_escalation_policies`, returning all items.

        :param page_size: Number of escalation policies to return per page. The maximum allowed value is 50.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param filter_query: Search query to filter escalation policies. Supports free-text search on the policy name (case-insensitive) and structured filters on ``team.id`` and ``tags``. When set, ``filter[team_id]`` , ``filter[user_id]`` , and ``filter[schedule_id]`` are ignored. Can't be combined with ``filter[tags]`` or ``filter[tags_any]``.
        :type filter_query: str, optional
        :param filter_team_id: Comma-separated list of team IDs. Returns escalation policies that belong to any of these teams or have a step targeting any of them.
        :type filter_team_id: str, optional
        :param filter_user_id: Comma-separated list of user IDs. Returns escalation policies with a step targeting any of these users.
        :type filter_user_id: str, optional
        :param filter_schedule_id: Comma-separated list of schedule IDs. Returns escalation policies with a step targeting any of these schedules.
        :type filter_schedule_id: str, optional
        :param filter_tags: Comma-separated list of ``key:value`` tags. Returns escalation policies that have all of these tags.
        :type filter_tags: str, optional
        :param filter_tags_any: Comma-separated list of ``key:value`` tags. Returns escalation policies that have at least one of these tags.
        :type filter_tags_any: str, optional
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``steps`` , ``steps.targets`` , ``steps.targets.schedule`` , ``user.color``. ``user.color`` populates the ``color`` attribute of users included through ``steps.targets``.
        :type include: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[EscalationPolicyListItem]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_team_id is not unset:
            kwargs["filter_team_id"] = filter_team_id

        if filter_user_id is not unset:
            kwargs["filter_user_id"] = filter_user_id

        if filter_schedule_id is not unset:
            kwargs["filter_schedule_id"] = filter_schedule_id

        if filter_tags is not unset:
            kwargs["filter_tags"] = filter_tags

        if filter_tags_any is not unset:
            kwargs["filter_tags_any"] = filter_tags_any

        if include is not unset:
            kwargs["include"] = include

        local_page_size = get_attribute_from_path(kwargs, "page_size", 20)
        endpoint = self._list_on_call_escalation_policies_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_on_call_pages(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        sort: Union[OnCallPagesSort, UnsetType] = unset,
    ) -> OnCallPagesResponse:
        """List On-Call Pages.

        Retrieve a paginated list of On-Call Pages, optionally filtered by a search query and sorted by a field.

        :param page_size: Number of On-Call Pages to return per page of results. The maximum allowed value is 1000.
        :type page_size: int, optional
        :param page_number: Page of results to return, starting at 0. ``page[number]`` multiplied by ``page[size]`` must be less than 50000.
        :type page_number: int, optional
        :param filter_query: Search query to filter Pages. Supports filters such as ``status`` , ``urgency`` , ``team`` , ``service`` , and ``tags`` , for example ``status:triggered``.
        :type filter_query: str, optional
        :param sort: Sort Pages by the given field. Only one field is allowed.
        :type sort: OnCallPagesSort, optional
        :rtype: OnCallPagesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_on_call_pages_endpoint.call_with_http_info(**kwargs)

    def list_on_call_pages_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        sort: Union[OnCallPagesSort, UnsetType] = unset,
    ) -> collections.abc.Iterable[OnCallPageData]:
        """List On-Call Pages.

        Provide a paginated version of :meth:`list_on_call_pages`, returning all items.

        :param page_size: Number of On-Call Pages to return per page of results. The maximum allowed value is 1000.
        :type page_size: int, optional
        :param page_number: Page of results to return, starting at 0. ``page[number]`` multiplied by ``page[size]`` must be less than 50000.
        :type page_number: int, optional
        :param filter_query: Search query to filter Pages. Supports filters such as ``status`` , ``urgency`` , ``team`` , ``service`` , and ``tags`` , for example ``status:triggered``.
        :type filter_query: str, optional
        :param sort: Sort Pages by the given field. Only one field is allowed.
        :type sort: OnCallPagesSort, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[OnCallPageData]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if sort is not unset:
            kwargs["sort"] = sort

        local_page_size = get_attribute_from_path(kwargs, "page_size", 100)
        endpoint = self._list_on_call_pages_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_on_call_schedules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> Schedules:
        """List On-Call schedules.

        Retrieve a list of On-Call schedules.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param filter_query: Search query to filter schedules. Supports free-text search on schedule name (case-insensitive, ``*`` wildcards), and structured filters such as ``team.id:<uuid>`` and ``user.id:<uuid>`` (multiple values can be combined with ``OR`` , e.g. ``user.id:(<uuid> OR <uuid>)`` ).
        :type filter_query: str, optional
        :param include: Comma-separated list of included relationships to be returned. Allowed value: ``teams``.
        :type include: str, optional
        :rtype: Schedules
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if include is not unset:
            kwargs["include"] = include

        return self._list_on_call_schedules_endpoint.call_with_http_info(**kwargs)

    def list_on_call_schedules_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
        filter_query: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[ScheduleListItem]:
        """List On-Call schedules.

        Provide a paginated version of :meth:`list_on_call_schedules`, returning all items.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :param filter_query: Search query to filter schedules. Supports free-text search on schedule name (case-insensitive, ``*`` wildcards), and structured filters such as ``team.id:<uuid>`` and ``user.id:<uuid>`` (multiple values can be combined with ``OR`` , e.g. ``user.id:(<uuid> OR <uuid>)`` ).
        :type filter_query: str, optional
        :param include: Comma-separated list of included relationships to be returned. Allowed value: ``teams``.
        :type include: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[ScheduleListItem]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if include is not unset:
            kwargs["include"] = include

        local_page_size = get_attribute_from_path(kwargs, "page_size", 10)
        endpoint = self._list_on_call_schedules_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_on_call_teams(
        self,
    ) -> OnCallTeamsResponse:
        """List On-Call teams.

        List all teams in the organization that have On-Call configured.

        :rtype: OnCallTeamsResponse
        """
        kwargs: Dict[str, Any] = {}
        return self._list_on_call_teams_endpoint.call_with_http_info(**kwargs)

    def list_on_call_user_configuration_policies(
        self,
        user_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> UserConfigurationPoliciesResponse:
        """List On-Call configuration policies for a user.

        List the configuration policies that apply to a user, with whether the user's current notification rules comply with each one.

        :param user_id: The user ID
        :type user_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: UserConfigurationPoliciesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        if include is not unset:
            kwargs["include"] = include

        return self._list_on_call_user_configuration_policies_endpoint.call_with_http_info(**kwargs)

    def list_on_call_user_configuration_policy_violations(
        self,
        user_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPoliciesResponse:
        """List configuration policies a user violates.

        List the configuration policies a user violates as of each policy's last evaluation.

        :param user_id: The user ID
        :type user_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPoliciesResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        if include is not unset:
            kwargs["include"] = include

        return self._list_on_call_user_configuration_policy_violations_endpoint.call_with_http_info(**kwargs)

    def list_schedule_overrides(
        self,
        schedule_id: str,
        filter_start: datetime,
        filter_end: datetime,
        *,
        include: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> Overrides:
        """List On-Call schedule overrides.

        Retrieve a list of overrides for the specified On-Call schedule within a given time range.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :param filter_start: Start of the time range to retrieve overrides for, in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``.
        :type filter_start: datetime
        :param filter_end: End of the time range to retrieve overrides for, in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``. The time range cannot exceed 45 days.
        :type filter_end: datetime
        :param include: Comma-separated list of related resources to include in the response. Allowed values: ``user`` , ``overridden_user`` , ``user.color``.
        :type include: str, optional
        :param page_size: Number of overrides to return per page. The maximum allowed value is 50.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional
        :rtype: Overrides
        """
        kwargs: Dict[str, Any] = {}
        kwargs["schedule_id"] = schedule_id

        kwargs["filter_start"] = filter_start

        kwargs["filter_end"] = filter_end

        if include is not unset:
            kwargs["include"] = include

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        return self._list_schedule_overrides_endpoint.call_with_http_info(**kwargs)

    def list_schedule_overrides_with_pagination(
        self,
        schedule_id: str,
        filter_start: datetime,
        filter_end: datetime,
        *,
        include: Union[str, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_number: Union[int, UnsetType] = unset,
    ) -> collections.abc.Iterable[OverrideData]:
        """List On-Call schedule overrides.

        Provide a paginated version of :meth:`list_schedule_overrides`, returning all items.

        :param schedule_id: The ID of the schedule.
        :type schedule_id: str
        :param filter_start: Start of the time range to retrieve overrides for, in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``.
        :type filter_start: datetime
        :param filter_end: End of the time range to retrieve overrides for, in RFC3339 format (for example, ``2025-05-07T02:53:01Z`` or ``2025-05-07T02:53:01+00:00`` ). If you use a time zone offset with ``+`` , URL-encode the ``+`` as ``%2B``. The time range cannot exceed 45 days.
        :type filter_end: datetime
        :param include: Comma-separated list of related resources to include in the response. Allowed values: ``user`` , ``overridden_user`` , ``user.color``.
        :type include: str, optional
        :param page_size: Number of overrides to return per page. The maximum allowed value is 50.
        :type page_size: int, optional
        :param page_number: Specific page number to return.
        :type page_number: int, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[OverrideData]
        """
        kwargs: Dict[str, Any] = {}
        kwargs["schedule_id"] = schedule_id

        kwargs["filter_start"] = filter_start

        kwargs["filter_end"] = filter_end

        if include is not unset:
            kwargs["include"] = include

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_number is not unset:
            kwargs["page_number"] = page_number

        local_page_size = get_attribute_from_path(kwargs, "page_size", 10)
        endpoint = self._list_schedule_overrides_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_param": "page_number",
            "page_start": 0,
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_user_notification_channels(
        self,
        user_id: str,
    ) -> ListNotificationChannelsResponse:
        """List On-Call notification channels for a user.

        List the notification channels for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :rtype: ListNotificationChannelsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        return self._list_user_notification_channels_endpoint.call_with_http_info(**kwargs)

    def list_user_notification_rules(
        self,
        user_id: str,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ListOnCallNotificationRulesResponse:
        """List On-Call notification rules for a user.

        List the notification rules for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``channel``.
        :type include: str, optional
        :rtype: ListOnCallNotificationRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["user_id"] = user_id

        return self._list_user_notification_rules_endpoint.call_with_http_info(**kwargs)

    def set_on_call_team_routing_rules(
        self,
        team_id: str,
        body: TeamRoutingRulesRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> TeamRoutingRules:
        """Set On-Call team routing rules.

        Set a team's On-Call routing rules

        :param team_id: The team ID
        :type team_id: str
        :type body: TeamRoutingRulesRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``rules`` , ``rules.policy``.
        :type include: str, optional
        :rtype: TeamRoutingRules
        """
        kwargs: Dict[str, Any] = {}
        kwargs["team_id"] = team_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._set_on_call_team_routing_rules_endpoint.call_with_http_info(**kwargs)

    def update_on_call_configuration_policy(
        self,
        policy_id: str,
        body: ConfigurationPolicyUpdateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPolicyResponse:
        """Update an On-Call configuration policy.

        Replace a configuration policy. Every attribute must be sent. When ``data.id`` is set, it must match ``policy_id``.

        :param policy_id: The configuration policy ID
        :type policy_id: str
        :type body: ConfigurationPolicyUpdateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_on_call_configuration_policy_endpoint.call_with_http_info(**kwargs)

    def update_on_call_escalation_policy(
        self,
        policy_id: str,
        body: EscalationPolicyUpdateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> EscalationPolicy:
        """Update On-Call escalation policy.

        Update an On-Call escalation policy

        :param policy_id: The ID of the escalation policy
        :type policy_id: str
        :type body: EscalationPolicyUpdateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``steps`` , ``steps.targets``.
        :type include: str, optional
        :rtype: EscalationPolicy
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_on_call_escalation_policy_endpoint.call_with_http_info(**kwargs)

    def update_on_call_schedule(
        self,
        schedule_id: str,
        body: ScheduleUpdateRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> Schedule:
        """Update On-Call schedule.

        Update a new On-Call schedule

        :param schedule_id: The ID of the schedule
        :type schedule_id: str
        :type body: ScheduleUpdateRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams`` , ``layers`` , ``layers.members`` , ``layers.members.user``.
        :type include: str, optional
        :rtype: Schedule
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["schedule_id"] = schedule_id

        kwargs["body"] = body

        return self._update_on_call_schedule_endpoint.call_with_http_info(**kwargs)

    def update_user_notification_rule(
        self,
        user_id: str,
        rule_id: str,
        body: UpdateOnCallNotificationRuleRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> OnCallNotificationRule:
        """Update an On-Call notification rule for a user.

        Update a notification rule for a user. The authenticated user must be the target user or have the ``on_call_admin`` permission

        :param user_id: The user ID
        :type user_id: str
        :param rule_id: The rule ID
        :type rule_id: str
        :type body: UpdateOnCallNotificationRuleRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``channel``.
        :type include: str, optional
        :rtype: OnCallNotificationRule
        """
        kwargs: Dict[str, Any] = {}
        kwargs["user_id"] = user_id

        kwargs["rule_id"] = rule_id

        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._update_user_notification_rule_endpoint.call_with_http_info(**kwargs)

    def validate_on_call_configuration_policies(
        self,
        body: ConfigurationPolicyValidationRequest,
        *,
        include: Union[str, UnsetType] = unset,
    ) -> ConfigurationPolicyValidationResponse:
        """Validate a notification rule change.

        Check a pending change to the caller's own notification rules against the configuration policies that apply to the caller, without saving it.
        This endpoint never blocks: it returns ``200`` with the enforced policies the change would break in ``data`` and the suggested ones in ``meta.unenforced_policies``.

        :type body: ConfigurationPolicyValidationRequest
        :param include: Comma-separated list of included relationships to be returned. Allowed values: ``teams``.
        :type include: str, optional
        :rtype: ConfigurationPolicyValidationResponse
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._validate_on_call_configuration_policies_endpoint.call_with_http_info(**kwargs)
