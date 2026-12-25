# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

import collections
from typing import Any, Dict, List, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    set_attribute_from_path,
    get_attribute_from_path,
    file_type,
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_rules_list_response import (
    CloudWorkloadSecurityAgentRulesListResponse,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_rule_response import (
    CloudWorkloadSecurityAgentRuleResponse,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_rule_create_request import (
    CloudWorkloadSecurityAgentRuleCreateRequest,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_rule_update_request import (
    CloudWorkloadSecurityAgentRuleUpdateRequest,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_policies_list_response import (
    CloudWorkloadSecurityAgentPoliciesListResponse,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_policy_response import (
    CloudWorkloadSecurityAgentPolicyResponse,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_policy_create_request import (
    CloudWorkloadSecurityAgentPolicyCreateRequest,
)
from datadog_api_client.v2.model.cloud_workload_security_agent_policy_update_request import (
    CloudWorkloadSecurityAgentPolicyUpdateRequest,
)
from datadog_api_client.v2.model.csm_threats_agent_events_response import CSMThreatsAgentEventsResponse
from datadog_api_client.v2.model.csm_threats_agent_events_search_request import CSMThreatsAgentEventsSearchRequest
from datadog_api_client.v2.model.csm_threats_agent_event import CSMThreatsAgentEvent


class CSMThreatsApi:
    """
    Workload Protection monitors file, network, and process activity across your environment to detect real-time threats to your infrastructure. See `Workload Protection <https://docs.datadoghq.com/security/workload_protection/>`_ for more information on setting up Workload Protection.

    **Note** : The ``/api/v2/security_monitoring/cloud_workload_security`` endpoints are deprecated. Use the ``/api/v2/remote_config/products/cws`` endpoints on all sites, including US1-FED.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_csm_threats_agent_policy_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy",
                "operation_id": "create_csm_threats_agent_policy",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CloudWorkloadSecurityAgentPolicyCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_csm_threats_agent_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/agent_rules",
                "operation_id": "create_csm_threats_agent_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CloudWorkloadSecurityAgentRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_csm_threats_agent_policy_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy/{policy_id}",
                "operation_id": "delete_csm_threats_agent_policy",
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

        self._delete_csm_threats_agent_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/agent_rules/{agent_rule_id}",
                "operation_id": "delete_csm_threats_agent_rule",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "agent_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "agent_rule_id",
                    "location": "path",
                },
                "policy_id": {
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._download_csm_threats_policy_endpoint = _Endpoint(
            settings={
                "response_type": (file_type,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy/download",
                "operation_id": "download_csm_threats_policy",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "policy_ids": {
                    "openapi_types": ([str],),
                    "attribute": "policy_ids",
                    "location": "query",
                    "collection_format": "multi",
                },
            },
            headers_map={
                "accept": ["application/zip", "application/json"],
            },
            api_client=api_client,
        )

        self._get_csm_threats_agent_policy_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy/{policy_id}",
                "operation_id": "get_csm_threats_agent_policy",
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

        self._get_csm_threats_agent_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/agent_rules/{agent_rule_id}",
                "operation_id": "get_csm_threats_agent_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "agent_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "agent_rule_id",
                    "location": "path",
                },
                "policy_id": {
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_csm_threats_agent_policies_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentPoliciesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy",
                "operation_id": "list_csm_threats_agent_policies",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_csm_threats_agent_rules_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentRulesListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/agent_rules",
                "operation_id": "list_csm_threats_agent_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "policy_id": {
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "query",
                },
                "query": {
                    "openapi_types": (str,),
                    "attribute": "query",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._search_csm_threats_agent_events_endpoint = _Endpoint(
            settings={
                "response_type": (CSMThreatsAgentEventsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/security_monitoring/cloud_workload_security/agent_events/search",
                "operation_id": "search_csm_threats_agent_events",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "openapi_types": (CSMThreatsAgentEventsSearchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_csm_threats_agent_policy_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentPolicyResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/policy/{policy_id}",
                "operation_id": "update_csm_threats_agent_policy",
                "http_method": "PATCH",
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
                    "openapi_types": (CloudWorkloadSecurityAgentPolicyUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_csm_threats_agent_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CloudWorkloadSecurityAgentRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/remote_config/products/cws/agent_rules/{agent_rule_id}",
                "operation_id": "update_csm_threats_agent_rule",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "agent_rule_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "agent_rule_id",
                    "location": "path",
                },
                "policy_id": {
                    "openapi_types": (str,),
                    "attribute": "policy_id",
                    "location": "query",
                },
                "body": {
                    "required": True,
                    "openapi_types": (CloudWorkloadSecurityAgentRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_csm_threats_agent_policy(
        self,
        body: CloudWorkloadSecurityAgentPolicyCreateRequest,
    ) -> CloudWorkloadSecurityAgentPolicyResponse:
        """Create a Workload Protection policy.

        Create a new Workload Protection policy with the given parameters.

        The policy name must be unique: a name already used by another policy returns a ``400`` error.
        A ``409`` error means the policies were changed by another request at the same time; retry the request.

        :param body: The definition of the new Agent policy
        :type body: CloudWorkloadSecurityAgentPolicyCreateRequest
        :rtype: CloudWorkloadSecurityAgentPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_csm_threats_agent_policy_endpoint.call_with_http_info(**kwargs)

    def create_csm_threats_agent_rule(
        self,
        body: CloudWorkloadSecurityAgentRuleCreateRequest,
    ) -> CloudWorkloadSecurityAgentRuleResponse:
        """Create a Workload Protection agent rule.

        Create a new Workload Protection agent rule with the given parameters.

        The ``expression`` attribute is written in the Security Agent Expression Language (SECL),
        for example ``exec.file.name == "sh"``. See `Agent expressions <https://docs.datadoghq.com/security/workload_protection/agent_expressions/>`_
        for the syntax and the list of available event types and fields.

        If ``policy_id`` is not set, the rule is added to the ``CWS_CUSTOM-canary`` policy. This policy is created if it does not exist yet.
        To add the rule to another policy, set ``policy_id`` to the ID of that policy, as returned by ``ListCSMThreatsAgentPolicies``.
        An unknown ``policy_id`` returns a ``404`` error. Instead of ``policy_id`` , ``monitoring`` and ``disabled`` can list the
        policies
        where the rule is enabled or disabled; they cannot be combined with ``policy_id``.
        Without ``monitoring`` or ``disabled`` , the rule is created disabled unless ``enabled`` is ``true`` , or ``enabled`` is
        not set and the rule has a ``kill`` or ``network_filter`` action that is not disabled.
        With them, the rule is enabled in the ``monitoring`` policies even when ``enabled`` is not set;
        set ``enabled`` to ``false`` to create the rule disabled in every listed policy.

        The rule name must be unique: a name already used by another rule returns a ``400`` error.
        A ``409`` error means the policies were changed by another request at the same time; retry the request.

        To add ``kill`` or ``network_filter`` actions, you need the ``security_monitoring_cws_agent_rules_actions`` permission.
        Without it, a request that contains these actions returns a ``403`` error, even if the actions are disabled.

        :param body: The definition of the new agent rule
        :type body: CloudWorkloadSecurityAgentRuleCreateRequest
        :rtype: CloudWorkloadSecurityAgentRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_csm_threats_agent_rule_endpoint.call_with_http_info(**kwargs)

    def delete_csm_threats_agent_policy(
        self,
        policy_id: str,
    ) -> None:
        """Delete a Workload Protection policy.

        Delete a specific Workload Protection policy.

        Datadog-managed policies cannot be deleted: the request returns a ``400`` error. This action cannot be undone.
        While a deployment impacting the policy is ongoing, the request returns a ``423`` error.

        :param policy_id: The ID of the Agent policy
        :type policy_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._delete_csm_threats_agent_policy_endpoint.call_with_http_info(**kwargs)

    def delete_csm_threats_agent_rule(
        self,
        agent_rule_id: str,
        *,
        policy_id: Union[str, UnsetType] = unset,
    ) -> None:
        """Delete a Workload Protection agent rule.

        Delete a specific Workload Protection agent rule.

        The rule is removed from every policy that contains it. Datadog-managed rules cannot be deleted: the request
        returns a ``400`` error.
        This action cannot be undone.

        :param agent_rule_id: The ID of the Agent rule
        :type agent_rule_id: str
        :param policy_id: Deprecated and ignored. The rule is deleted from every policy that contains it.
        :type policy_id: str, optional
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["agent_rule_id"] = agent_rule_id

        if policy_id is not unset:
            kwargs["policy_id"] = policy_id

        return self._delete_csm_threats_agent_rule_endpoint.call_with_http_info(**kwargs)

    def download_csm_threats_policy(
        self,
        *,
        policy_ids: Union[List[str], UnsetType] = unset,
    ) -> file_type:
        """Download the Workload Protection policy.

        The download endpoint generates Workload Protection policy files from your currently active
        Workload Protection agent rules, and downloads them as a ZIP archive of ``.policy`` files. These files can then be
        deployed to
        your agents to update the policy running in your environment.

        Set ``policy_ids`` to choose the policies to download.

        :param policy_ids: The IDs of the policies to download. Repeat the parameter to download several policies.
            Without it, the ``CWS_CUSTOM-canary`` policy (or, if it does not exist, the legacy custom policy) and the
            Datadog-managed policies are downloaded.
            An unknown policy ID returns a ``404`` error.
        :type policy_ids: [str], optional
        :rtype: file_type
        """
        kwargs: Dict[str, Any] = {}
        if policy_ids is not unset:
            kwargs["policy_ids"] = policy_ids

        return self._download_csm_threats_policy_endpoint.call_with_http_info(**kwargs)

    def get_csm_threats_agent_policy(
        self,
        policy_id: str,
    ) -> CloudWorkloadSecurityAgentPolicyResponse:
        """Get a Workload Protection policy.

        Get the details of a specific Workload Protection policy.

        :param policy_id: The ID of the Agent policy
        :type policy_id: str
        :rtype: CloudWorkloadSecurityAgentPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        return self._get_csm_threats_agent_policy_endpoint.call_with_http_info(**kwargs)

    def get_csm_threats_agent_rule(
        self,
        agent_rule_id: str,
        *,
        policy_id: Union[str, UnsetType] = unset,
    ) -> CloudWorkloadSecurityAgentRuleResponse:
        """Get a Workload Protection agent rule.

        Get the details of a specific Workload Protection agent rule.

        :param agent_rule_id: The ID of the Agent rule
        :type agent_rule_id: str
        :param policy_id: The ID of the Agent policy
        :type policy_id: str, optional
        :rtype: CloudWorkloadSecurityAgentRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["agent_rule_id"] = agent_rule_id

        if policy_id is not unset:
            kwargs["policy_id"] = policy_id

        return self._get_csm_threats_agent_rule_endpoint.call_with_http_info(**kwargs)

    def list_csm_threats_agent_policies(
        self,
        *,
        query: Union[str, UnsetType] = unset,
    ) -> CloudWorkloadSecurityAgentPoliciesListResponse:
        """Get all Workload Protection policies.

        Get the list of Workload Protection policies.

        Set ``query`` to only return the policies that match a search query.

        :param query: A search query to filter the Agent policies: free text, ``attribute:value`` terms such as ``enabled:true``
            (negated with ``-`` , several values with ``attribute:(a OR b)`` ), or both.
            Supported attributes are ``enabled`` , ``datadogManaged`` , ``policyId`` , ``name`` , ``creator`` , ``policyType`` , and
            ``automatedResponse``.
            An unknown attribute or an invalid value returns a ``400`` error.
        :type query: str, optional
        :rtype: CloudWorkloadSecurityAgentPoliciesListResponse
        """
        kwargs: Dict[str, Any] = {}
        if query is not unset:
            kwargs["query"] = query

        return self._list_csm_threats_agent_policies_endpoint.call_with_http_info(**kwargs)

    def list_csm_threats_agent_rules(
        self,
        *,
        policy_id: Union[str, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
    ) -> CloudWorkloadSecurityAgentRulesListResponse:
        """Get all Workload Protection agent rules.

        Get the list of Workload Protection agent rules.

        Set ``policy_id`` to only return the rules of one policy. Without it, the rules of all policies are returned.
        An unknown ``policy_id`` returns a ``404`` error.
        Set ``query`` to only return the rules that match a search query.

        :param policy_id: The ID of the Agent policy
        :type policy_id: str, optional
        :param query: A search query to filter the Agent rules: free text, ``attribute:value`` terms such as ``name:my_agent_rule``
            (negated with ``-`` , several values with ``attribute:(a OR b)`` ), or both.
            Supported attributes are ``agentRuleId`` , ``name`` , ``description`` , ``category`` , ``defaultRule`` , ``automatedResponse`` ,
            ``agentPlatform`` , ``policyName`` , ``policyId`` , ``creator`` , ``tag`` , ``tactic`` , and ``technique``.
            An unknown attribute or an invalid value returns a ``400`` error.
        :type query: str, optional
        :rtype: CloudWorkloadSecurityAgentRulesListResponse
        """
        kwargs: Dict[str, Any] = {}
        if policy_id is not unset:
            kwargs["policy_id"] = policy_id

        if query is not unset:
            kwargs["query"] = query

        return self._list_csm_threats_agent_rules_endpoint.call_with_http_info(**kwargs)

    def search_csm_threats_agent_events(
        self,
        *,
        body: Union[CSMThreatsAgentEventsSearchRequest, UnsetType] = unset,
    ) -> CSMThreatsAgentEventsResponse:
        """Search Workload Protection agent events.

        Search the events sent by the Workload Protection agent, as shown in the Agent Events explorer.
        Results are paginated `similarly to logs <https://docs.datadoghq.com/logs/guide/collect-multiple-logs-with-pagination>`_ : pass ``meta.page.after`` from a response as ``page.cursor``
        to get the next page.

        The query is always scoped to Workload Protection agent events. Internal agent events are excluded
        unless ``filter.include_internal_events`` is ``true``. Results respect the caller's data access restrictions.

        :type body: CSMThreatsAgentEventsSearchRequest, optional
        :rtype: CSMThreatsAgentEventsResponse
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        return self._search_csm_threats_agent_events_endpoint.call_with_http_info(**kwargs)

    def search_csm_threats_agent_events_with_pagination(
        self,
        *,
        body: Union[CSMThreatsAgentEventsSearchRequest, UnsetType] = unset,
    ) -> collections.abc.Iterable[CSMThreatsAgentEvent]:
        """Search Workload Protection agent events.

        Provide a paginated version of :meth:`search_csm_threats_agent_events`, returning all items.

        :type body: CSMThreatsAgentEventsSearchRequest, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[CSMThreatsAgentEvent]
        """
        kwargs: Dict[str, Any] = {}
        if body is not unset:
            kwargs["body"] = body

        local_page_size = get_attribute_from_path(kwargs, "body.page.limit", 10)
        endpoint = self._search_csm_threats_agent_events_endpoint
        set_attribute_from_path(kwargs, "body.page.limit", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "cursor_param": "body.page.cursor",
            "cursor_path": "meta.page.after",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def update_csm_threats_agent_policy(
        self,
        policy_id: str,
        body: CloudWorkloadSecurityAgentPolicyUpdateRequest,
    ) -> CloudWorkloadSecurityAgentPolicyResponse:
        """Update a Workload Protection policy.

        Update a specific Workload Protection policy.
        Returns the policy object when the request is successful.

        Datadog-managed policies cannot be updated: the request returns a ``400`` error.
        The policy name must be unique: a name already used by another policy returns a ``400`` error.
        Use ``rules`` to change the status of rules in the policy. Making a rule ``blocking`` without the
        ``security_monitoring_cws_agent_rules_actions`` permission returns a ``403`` error.
        While a deployment impacting the policy is ongoing, the request returns a ``423`` error.
        A ``409`` error means the policies were changed by another request at the same time; retry the request.

        :param policy_id: The ID of the Agent policy
        :type policy_id: str
        :param body: New definition of the Agent policy
        :type body: CloudWorkloadSecurityAgentPolicyUpdateRequest
        :rtype: CloudWorkloadSecurityAgentPolicyResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["policy_id"] = policy_id

        kwargs["body"] = body

        return self._update_csm_threats_agent_policy_endpoint.call_with_http_info(**kwargs)

    def update_csm_threats_agent_rule(
        self,
        agent_rule_id: str,
        body: CloudWorkloadSecurityAgentRuleUpdateRequest,
        *,
        policy_id: Union[str, UnsetType] = unset,
    ) -> CloudWorkloadSecurityAgentRuleResponse:
        """Update a Workload Protection agent rule.

        Update a specific Workload Protection Agent rule.
        Returns the agent rule object when the request is successful.

        The ``expression`` attribute is written in the Security Agent Expression Language (SECL).
        See `Agent expressions <https://docs.datadoghq.com/security/workload_protection/agent_expressions/>`_ for the syntax.

        To add ``kill`` or ``network_filter`` actions, you need the ``security_monitoring_cws_agent_rules_actions`` permission.
        Without it, a request that contains these actions returns a ``403`` error, even if the actions are disabled.

        The request body ``data.id`` is required and must match the ``agent_rule_id`` path parameter, otherwise the request
        returns a ``400`` error.
        The ``policy_id`` attribute cannot be combined with ``monitoring`` or ``disabled``.
        While a deployment impacting the rule's policies is ongoing, the request returns a ``423`` error.
        A ``409`` error means the policies were changed by another request at the same time; retry the request.

        :param agent_rule_id: The ID of the Agent rule
        :type agent_rule_id: str
        :param body: New definition of the agent rule
        :type body: CloudWorkloadSecurityAgentRuleUpdateRequest
        :param policy_id: Deprecated and ignored. To choose the policies to update, set the ``policy_id`` , ``monitoring`` , or ``disabled`` attributes of the request body instead.
        :type policy_id: str, optional
        :rtype: CloudWorkloadSecurityAgentRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["agent_rule_id"] = agent_rule_id

        if policy_id is not unset:
            kwargs["policy_id"] = policy_id

        kwargs["body"] = body

        return self._update_csm_threats_agent_rule_endpoint.call_with_http_info(**kwargs)
