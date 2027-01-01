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
    set_attribute_from_path,
    get_attribute_from_path,
    UnsetType,
    unset,
    UUID,
)
from datadog_api_client.v2.model.list_campaigns_response import ListCampaignsResponse
from datadog_api_client.v2.model.campaign_response import CampaignResponse
from datadog_api_client.v2.model.create_campaign_request import CreateCampaignRequest
from datadog_api_client.v2.model.update_campaign_request import UpdateCampaignRequest
from datadog_api_client.v2.model.outcomes_response import OutcomesResponse
from datadog_api_client.v2.model.outcomes_response_data_item import OutcomesResponseDataItem
from datadog_api_client.v2.model.update_outcomes_async_request import UpdateOutcomesAsyncRequest
from datadog_api_client.v2.model.outcomes_batch_response import OutcomesBatchResponse
from datadog_api_client.v2.model.outcomes_batch_request import OutcomesBatchRequest
from datadog_api_client.v2.model.list_rules_response import ListRulesResponse
from datadog_api_client.v2.model.list_rules_response_data_item import ListRulesResponseDataItem
from datadog_api_client.v2.model.create_rule_response import CreateRuleResponse
from datadog_api_client.v2.model.create_rule_request import CreateRuleRequest
from datadog_api_client.v2.model.update_rule_response import UpdateRuleResponse
from datadog_api_client.v2.model.update_rule_request import UpdateRuleRequest
from datadog_api_client.v2.model.list_scorecards_response import ListScorecardsResponse
from datadog_api_client.v2.model.list_scorecard_scores_response import ListScorecardScoresResponse
from datadog_api_client.v2.model.scorecard_scores_aggregation import ScorecardScoresAggregation


class ScorecardsApi:
    """
    API to create and update scorecard rules and outcomes. See `Scorecards <https://docs.datadoghq.com/service_catalog/scorecards>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_scorecard_campaign_endpoint = _Endpoint(
            settings={
                "response_type": (CampaignResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/campaigns",
                "operation_id": "create_scorecard_campaign",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateCampaignRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_scorecard_outcomes_batch_endpoint = _Endpoint(
            settings={
                "response_type": (OutcomesBatchResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/outcomes/batch",
                "operation_id": "create_scorecard_outcomes_batch",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (OutcomesBatchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_scorecard_rule_endpoint = _Endpoint(
            settings={
                "response_type": (CreateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules",
                "operation_id": "create_scorecard_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (CreateRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_scorecard_campaign_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/campaigns/{campaign_id}",
                "operation_id": "delete_scorecard_campaign",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "campaign_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "campaign_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._delete_scorecard_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules/{rule_id}",
                "operation_id": "delete_scorecard_rule",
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

        self._get_scorecard_campaign_endpoint = _Endpoint(
            settings={
                "response_type": (CampaignResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/campaigns/{campaign_id}",
                "operation_id": "get_scorecard_campaign",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "campaign_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "campaign_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "include_meta": {
                    "openapi_types": (bool,),
                    "attribute": "include_meta",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._link_workflow_to_scorecard_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules/{rule_id}/workflow/{workflow_id}",
                "operation_id": "link_workflow_to_scorecard_rule",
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
                "workflow_id": {
                    "required": True,
                    "openapi_types": (UUID,),
                    "attribute": "workflow_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._list_scorecard_campaigns_endpoint = _Endpoint(
            settings={
                "response_type": (ListCampaignsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/campaigns",
                "operation_id": "list_scorecard_campaigns",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_limit": {
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "filter_campaign_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][name]",
                    "location": "query",
                },
                "filter_campaign_status": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][status]",
                    "location": "query",
                },
                "filter_campaign_owner": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][owner]",
                    "location": "query",
                },
                "filter_campaign_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][id]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][id]",
                    "location": "query",
                },
                "filter_rule_level": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][level]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][name]",
                    "location": "query",
                },
                "filter_rule_owner": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][owner]",
                    "location": "query",
                },
                "filter_rule_scorecard_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][scorecard_id]",
                    "location": "query",
                },
                "filter_rule_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][enabled]",
                    "location": "query",
                },
                "filter_rule_custom": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][custom]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "include_meta": {
                    "openapi_types": (bool,),
                    "attribute": "include_meta",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_scorecard_outcomes_endpoint = _Endpoint(
            settings={
                "response_type": (OutcomesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/outcomes",
                "operation_id": "list_scorecard_outcomes",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "fields_outcome": {
                    "openapi_types": (str,),
                    "attribute": "fields[outcome]",
                    "location": "query",
                },
                "fields_rule": {
                    "openapi_types": (str,),
                    "attribute": "fields[rule]",
                    "location": "query",
                },
                "filter_outcome_service_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[outcome][service_name]",
                    "location": "query",
                },
                "filter_outcome_state": {
                    "openapi_types": (str,),
                    "attribute": "filter[outcome][state]",
                    "location": "query",
                },
                "filter_rule_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][enabled]",
                    "location": "query",
                },
                "filter_rule_is_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][is_enabled]",
                    "location": "query",
                },
                "filter_rule_is_custom": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][is_custom]",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][id]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][name]",
                    "location": "query",
                },
                "filter_rule_level": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][level]",
                    "location": "query",
                },
                "filter_rule_owner": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][owner]",
                    "location": "query",
                },
                "filter_rule_scorecard_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][scorecard_id]",
                    "location": "query",
                },
                "filter_campaign_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][id]",
                    "location": "query",
                },
                "filter_entity_reference": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][reference]",
                    "location": "query",
                },
                "filter_entity_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][query]",
                    "location": "query",
                },
                "filter_entity_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][tags]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_scorecard_rules_endpoint = _Endpoint(
            settings={
                "response_type": (ListRulesResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules",
                "operation_id": "list_scorecard_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "include": {
                    "openapi_types": (str,),
                    "attribute": "include",
                    "location": "query",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][id]",
                    "location": "query",
                },
                "filter_rule_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][enabled]",
                    "location": "query",
                },
                "filter_rule_custom": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][custom]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][name]",
                    "location": "query",
                },
                "filter_rule_description": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][description]",
                    "location": "query",
                },
                "fields_rule": {
                    "openapi_types": (str,),
                    "attribute": "fields[rule]",
                    "location": "query",
                },
                "fields_scorecard": {
                    "openapi_types": (str,),
                    "attribute": "fields[scorecard]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_scorecards_endpoint = _Endpoint(
            settings={
                "response_type": (ListScorecardsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/scorecards",
                "operation_id": "list_scorecards",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
                    "location": "query",
                },
                "filter_scorecard_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[scorecard][id]",
                    "location": "query",
                },
                "filter_scorecard_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[scorecard][name]",
                    "location": "query",
                },
                "filter_scorecard_description": {
                    "openapi_types": (str,),
                    "attribute": "filter[scorecard][description]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_scorecard_scores_endpoint = _Endpoint(
            settings={
                "response_type": (ListScorecardScoresResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/scores/{aggregation}",
                "operation_id": "list_scorecard_scores",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "aggregation": {
                    "required": True,
                    "openapi_types": (ScorecardScoresAggregation,),
                    "attribute": "aggregation",
                    "location": "path",
                },
                "filter_rule_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][id]",
                    "location": "query",
                },
                "filter_rule_name": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][name]",
                    "location": "query",
                },
                "filter_rule_level": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][level]",
                    "location": "query",
                },
                "filter_rule_scorecard_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][scorecard_id]",
                    "location": "query",
                },
                "filter_rule_is_custom": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][is_custom]",
                    "location": "query",
                },
                "filter_rule_is_enabled": {
                    "openapi_types": (bool,),
                    "attribute": "filter[rule][is_enabled]",
                    "location": "query",
                },
                "filter_rule_owner": {
                    "openapi_types": (str,),
                    "attribute": "filter[rule][owner]",
                    "location": "query",
                },
                "filter_campaign_id": {
                    "openapi_types": (str,),
                    "attribute": "filter[campaign][id]",
                    "location": "query",
                },
                "filter_entity_reference": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][reference]",
                    "location": "query",
                },
                "filter_entity_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][query]",
                    "location": "query",
                },
                "filter_entity_tags": {
                    "openapi_types": (str,),
                    "attribute": "filter[entity][tags]",
                    "location": "query",
                },
                "fields_score": {
                    "openapi_types": (str,),
                    "attribute": "fields[score]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (str,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_offset": {
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_size": {
                    "openapi_types": (int,),
                    "attribute": "page[size]",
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

        self._unlink_workflow_from_scorecard_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules/{rule_id}/workflow",
                "operation_id": "unlink_workflow_from_scorecard_rule",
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

        self._update_scorecard_campaign_endpoint = _Endpoint(
            settings={
                "response_type": (CampaignResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/campaigns/{campaign_id}",
                "operation_id": "update_scorecard_campaign",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "campaign_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "campaign_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (UpdateCampaignRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_scorecard_outcomes_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/outcomes",
                "operation_id": "update_scorecard_outcomes",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (UpdateOutcomesAsyncRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["*/*"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_scorecard_rule_endpoint = _Endpoint(
            settings={
                "response_type": (UpdateRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/scorecard/rules/{rule_id}",
                "operation_id": "update_scorecard_rule",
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
                    "openapi_types": (UpdateRuleRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_scorecard_campaign(
        self,
        body: CreateCampaignRequest,
    ) -> CampaignResponse:
        """Create a new campaign.

        Creates a new scorecard campaign. A key already used in the organization returns 409.
        The response includes the campaign's ``policy_scope`` in ``included`` when the campaign has a scope.

        :param body: Campaign data.
        :type body: CreateCampaignRequest
        :rtype: CampaignResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_scorecard_campaign_endpoint.call_with_http_info(**kwargs)

    def create_scorecard_outcomes_batch(
        self,
        body: OutcomesBatchRequest,
    ) -> OutcomesBatchResponse:
        """Create outcomes batch. **Deprecated**.

        Sets multiple service-rule outcomes in a single batched request.

        :param body: Set of scorecard outcomes.
        :type body: OutcomesBatchRequest
        :rtype: OutcomesBatchResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        warnings.warn("create_scorecard_outcomes_batch is deprecated", DeprecationWarning, stacklevel=2)
        return self._create_scorecard_outcomes_batch_endpoint.call_with_http_info(**kwargs)

    def create_scorecard_rule(
        self,
        body: CreateRuleRequest,
    ) -> CreateRuleResponse:
        """Create a new rule.

        Creates a new rule. ``enabled`` defaults to ``true`` and ``level`` defaults to ``3``.
        To create a rule evaluated by Datadog, send ``policy_type: ddsql`` with a DDSQL query in ``policy_definition`` ; Datadog runs the query before saving the rule.
        To create a manual rule, omit both and post its outcomes with the outcomes API, or link a workflow that posts them.
        A rule name already used in the organization, an unknown ``scorecard_id`` , or an invalid DDSQL query returns 400. For an invalid query, the ``code`` field of the error in the raw response body is the reason, such as ``invalid_syntax`` or ``missing_columns``.

        :param body: Rule attributes.
        :type body: CreateRuleRequest
        :rtype: CreateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_scorecard_rule_endpoint.call_with_http_info(**kwargs)

    def delete_scorecard_campaign(
        self,
        campaign_id: str,
    ) -> None:
        """Delete a campaign.

        Deletes a single campaign by ID or key. A ``campaign_id`` that is a UUID is read as the campaign ID; any other value is read as the campaign key.

        :param campaign_id: Campaign ID or key.
        :type campaign_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["campaign_id"] = campaign_id

        return self._delete_scorecard_campaign_endpoint.call_with_http_info(**kwargs)

    def delete_scorecard_rule(
        self,
        rule_id: str,
    ) -> None:
        """Delete a rule.

        Deletes a single rule. When it is the last rule of its scorecard, the scorecard is deleted too, and the response is 200 with the deleted rule in ``data``.
        Otherwise, the response is 204 with no body.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._delete_scorecard_rule_endpoint.call_with_http_info(**kwargs)

    def get_scorecard_campaign(
        self,
        campaign_id: str,
        *,
        include: Union[str, UnsetType] = unset,
        include_meta: Union[bool, UnsetType] = unset,
    ) -> CampaignResponse:
        """Get a campaign.

        Fetches a single campaign by ID or key. A ``campaign_id`` that is a UUID is read as the campaign ID; any other value is read as the campaign key.

        :param campaign_id: Campaign ID or key.
        :type campaign_id: str
        :param include: Set to ``scores`` to return the score of the campaign and of its rules in ``included``. Other values return 400.
        :type include: str, optional
        :param include_meta: Set to ``true`` to return the entity and rule counts of the campaign in its ``meta``.
        :type include_meta: bool, optional
        :rtype: CampaignResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["campaign_id"] = campaign_id

        if include is not unset:
            kwargs["include"] = include

        if include_meta is not unset:
            kwargs["include_meta"] = include_meta

        return self._get_scorecard_campaign_endpoint.call_with_http_info(**kwargs)

    def link_workflow_to_scorecard_rule(
        self,
        rule_id: str,
        workflow_id: UUID,
    ) -> None:
        """Link a workflow to a rule.

        Links a workflow to a rule, replacing any workflow already linked. Linking does not run the workflow: the workflow runs on its own trigger, such as a schedule, and posts the rule's outcomes with the outcomes API.
        The link lets the Scorecards UI show the workflow and its runs on the rule. Datadog checks only that ``workflow_id`` is a UUID, not that the workflow exists.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :param workflow_id: The ID of the workflow to link, a UUID.
        :type workflow_id: UUID
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["workflow_id"] = workflow_id

        return self._link_workflow_to_scorecard_rule_endpoint.call_with_http_info(**kwargs)

    def list_scorecard_campaigns(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        filter_campaign_name: Union[str, UnsetType] = unset,
        filter_campaign_status: Union[str, UnsetType] = unset,
        filter_campaign_owner: Union[str, UnsetType] = unset,
        filter_campaign_id: Union[str, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_level: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_owner: Union[str, UnsetType] = unset,
        filter_rule_scorecard_id: Union[str, UnsetType] = unset,
        filter_rule_enabled: Union[bool, UnsetType] = unset,
        filter_rule_custom: Union[bool, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        include_meta: Union[bool, UnsetType] = unset,
    ) -> ListCampaignsResponse:
        """List all campaigns.

        Fetches all scorecard campaigns. Filters on campaign attributes and on rules combine: a campaign is returned when it matches the campaign filters and contains at least one rule that matches the rule filters.

        :param page_size: Maximum number of campaigns to return, up to 25. Larger values are lowered to 25.
        :type page_size: int, optional
        :param page_limit: Deprecated. Maximum number of campaigns to return. Use ``page[size]`` instead.
        :type page_limit: int, optional
        :param page_offset: Offset for pagination.
        :type page_offset: int, optional
        :param filter_campaign_name: Filter campaigns by name (full-text search).
        :type filter_campaign_name: str, optional
        :param filter_campaign_status: Filter campaigns by status, as a comma-separated list of ``not_started`` , ``in_progress`` , and ``completed``. Other values return 400.
        :type filter_campaign_status: str, optional
        :param filter_campaign_owner: Filter campaigns by owning team IDs, as a comma-separated list.
        :type filter_campaign_owner: str, optional
        :param filter_campaign_id: Filter campaigns by IDs, as a comma-separated list of UUIDs. Other values return 400.
        :type filter_campaign_id: str, optional
        :param filter_rule_id: Return campaigns that contain one of these rules, as a comma-separated list of rule IDs.
        :type filter_rule_id: str, optional
        :param filter_rule_level: Return campaigns that contain a rule of one of these levels, as a comma-separated list. Values that are not numbers return 400.
        :type filter_rule_level: str, optional
        :param filter_rule_name: Return campaigns that contain a rule with this name.
        :type filter_rule_name: str, optional
        :param filter_rule_owner: Return campaigns that contain a rule owned by one of these team handles, as a comma-separated list.
        :type filter_rule_owner: str, optional
        :param filter_rule_scorecard_id: Return campaigns that contain a rule of one of these scorecards, as a comma-separated list of scorecard IDs.
        :type filter_rule_scorecard_id: str, optional
        :param filter_rule_enabled: Return campaigns that contain an enabled ( ``true`` ) or disabled ( ``false`` ) rule.
        :type filter_rule_enabled: bool, optional
        :param filter_rule_custom: Return campaigns that contain a custom ( ``true`` ) or built-in ( ``false`` ) rule.
        :type filter_rule_custom: bool, optional
        :param sort: Comma-separated list of fields to sort by: ``name`` , ``key`` , ``urgency`` , ``due_date`` , ``status`` , ``priority`` , ``created_at`` , or ``modified_at``.
            Prefix a field with ``-`` to sort in descending order. Unknown fields are ignored.
        :type sort: str, optional
        :param include: Set to ``scores`` to return the score of each campaign and of its rules in ``included``. Other values return 400.
        :type include: str, optional
        :param include_meta: Set to ``true`` to return the entity and rule counts of each campaign in its ``meta``.
        :type include_meta: bool, optional
        :rtype: ListCampaignsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if filter_campaign_name is not unset:
            kwargs["filter_campaign_name"] = filter_campaign_name

        if filter_campaign_status is not unset:
            kwargs["filter_campaign_status"] = filter_campaign_status

        if filter_campaign_owner is not unset:
            kwargs["filter_campaign_owner"] = filter_campaign_owner

        if filter_campaign_id is not unset:
            kwargs["filter_campaign_id"] = filter_campaign_id

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_level is not unset:
            kwargs["filter_rule_level"] = filter_rule_level

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_owner is not unset:
            kwargs["filter_rule_owner"] = filter_rule_owner

        if filter_rule_scorecard_id is not unset:
            kwargs["filter_rule_scorecard_id"] = filter_rule_scorecard_id

        if filter_rule_enabled is not unset:
            kwargs["filter_rule_enabled"] = filter_rule_enabled

        if filter_rule_custom is not unset:
            kwargs["filter_rule_custom"] = filter_rule_custom

        if sort is not unset:
            kwargs["sort"] = sort

        if include is not unset:
            kwargs["include"] = include

        if include_meta is not unset:
            kwargs["include_meta"] = include_meta

        return self._list_scorecard_campaigns_endpoint.call_with_http_info(**kwargs)

    def list_scorecard_outcomes(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        fields_outcome: Union[str, UnsetType] = unset,
        fields_rule: Union[str, UnsetType] = unset,
        filter_outcome_service_name: Union[str, UnsetType] = unset,
        filter_outcome_state: Union[str, UnsetType] = unset,
        filter_rule_enabled: Union[bool, UnsetType] = unset,
        filter_rule_is_enabled: Union[bool, UnsetType] = unset,
        filter_rule_is_custom: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_level: Union[str, UnsetType] = unset,
        filter_rule_owner: Union[str, UnsetType] = unset,
        filter_rule_scorecard_id: Union[str, UnsetType] = unset,
        filter_campaign_id: Union[str, UnsetType] = unset,
        filter_entity_reference: Union[str, UnsetType] = unset,
        filter_entity_query: Union[str, UnsetType] = unset,
        filter_entity_tags: Union[str, UnsetType] = unset,
    ) -> OutcomesResponse:
        """List all rule outcomes.

        Fetches rule outcomes. The request must have at least one of these filters, or it returns 400: ``filter[rule][id]`` , ``filter[rule][scorecard_id]`` , ``filter[rule][name]`` , ``filter[rule][level]`` , ``filter[rule][owner]`` , ``filter[rule][is_enabled]`` , ``filter[rule][is_custom]`` , ``filter[campaign][id]`` , ``filter[entity][tags]`` , ``filter[entity][query]`` , ``filter[entity][reference]`` , or the deprecated ``filter[outcome][service_name]``.
        To list the outcomes of every enabled rule, add ``filter[rule][is_enabled]=true``.
        Outcomes written through the API show up after asynchronous processing, usually within a few minutes.

        :param page_size: Number of outcomes to return, up to 1000.
        :type page_size: int, optional
        :param page_offset: Specific offset to use as the beginning of the returned page.
        :type page_offset: int, optional
        :param include: Comma-separated list of related resources to return in ``included`` : ``rule`` , ``entity`` , ``scorecard`` , and ``execution_state`` (with ``rule`` , the latest evaluation and indexing of each rule). Unknown values are ignored.
        :type include: str, optional
        :param sort: Comma-separated list of fields to sort by: ``entity`` , ``entity.kind`` , ``entity.name`` , ``rule`` , ``rule.name`` , ``source`` , ``state`` , ``created_at`` , ``modified_at`` , or ``modified_by``.
            Prefix a field with ``-`` to sort in descending order. Unknown fields are ignored.
        :type sort: str, optional
        :param fields_outcome: Deprecated. Return only specified values in the outcome attributes.
        :type fields_outcome: str, optional
        :param fields_rule: Return only specified values in the included rule details.
        :type fields_rule: str, optional
        :param filter_outcome_service_name: Deprecated. Filter outcomes on a specific service name. Use ``filter[entity][reference]=service:NAME`` or ``filter[entity][query]`` instead.
        :type filter_outcome_service_name: str, optional
        :param filter_outcome_state: Filter outcomes by state, as a comma-separated list of ``pass`` , ``fail`` , ``skip`` , and ``n/a`` (no data). Other values return 400.
        :type filter_outcome_state: str, optional
        :param filter_rule_enabled: Deprecated. Filter outcomes based on whether a rule is enabled or disabled. Use ``filter[rule][is_enabled]`` instead.
        :type filter_rule_enabled: bool, optional
        :param filter_rule_is_enabled: Filter outcomes on whether their rule is enabled ( ``true`` ) or disabled ( ``false`` ).
        :type filter_rule_is_enabled: bool, optional
        :param filter_rule_is_custom: Filter outcomes on whether their rule is a custom rule ( ``true`` ) or a built-in rule ( ``false`` ).
        :type filter_rule_is_custom: bool, optional
        :param filter_rule_id: Filter outcomes on rule IDs, as a comma-separated list.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Filter outcomes based on rule name.
        :type filter_rule_name: str, optional
        :param filter_rule_level: Filter outcomes on rule levels, as a comma-separated list.
        :type filter_rule_level: str, optional
        :param filter_rule_owner: Filter outcomes on the team handles that own their rule, as a comma-separated list.
        :type filter_rule_owner: str, optional
        :param filter_rule_scorecard_id: Filter outcomes on the scorecards of their rule, as a comma-separated list of scorecard IDs.
        :type filter_rule_scorecard_id: str, optional
        :param filter_campaign_id: Filter outcomes on the campaigns that contain their entity and rule, as a comma-separated list of campaign IDs.
        :type filter_campaign_id: str, optional
        :param filter_entity_reference: Filter outcomes on one entity, as an entity reference such as ``service:my-service``. An invalid reference returns 400.
        :type filter_entity_reference: str, optional
        :param filter_entity_query: Filter outcomes with an entity query, such as ``kind:service AND team:my-team``. An invalid query returns 400.
        :type filter_entity_query: str, optional
        :param filter_entity_tags: Filter outcomes on entity tags, as a comma-separated list. An outcome matches when its entity has any of the tags.
        :type filter_entity_tags: str, optional
        :rtype: OutcomesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if include is not unset:
            kwargs["include"] = include

        if sort is not unset:
            kwargs["sort"] = sort

        if fields_outcome is not unset:
            kwargs["fields_outcome"] = fields_outcome

        if fields_rule is not unset:
            kwargs["fields_rule"] = fields_rule

        if filter_outcome_service_name is not unset:
            kwargs["filter_outcome_service_name"] = filter_outcome_service_name

        if filter_outcome_state is not unset:
            kwargs["filter_outcome_state"] = filter_outcome_state

        if filter_rule_enabled is not unset:
            kwargs["filter_rule_enabled"] = filter_rule_enabled

        if filter_rule_is_enabled is not unset:
            kwargs["filter_rule_is_enabled"] = filter_rule_is_enabled

        if filter_rule_is_custom is not unset:
            kwargs["filter_rule_is_custom"] = filter_rule_is_custom

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_level is not unset:
            kwargs["filter_rule_level"] = filter_rule_level

        if filter_rule_owner is not unset:
            kwargs["filter_rule_owner"] = filter_rule_owner

        if filter_rule_scorecard_id is not unset:
            kwargs["filter_rule_scorecard_id"] = filter_rule_scorecard_id

        if filter_campaign_id is not unset:
            kwargs["filter_campaign_id"] = filter_campaign_id

        if filter_entity_reference is not unset:
            kwargs["filter_entity_reference"] = filter_entity_reference

        if filter_entity_query is not unset:
            kwargs["filter_entity_query"] = filter_entity_query

        if filter_entity_tags is not unset:
            kwargs["filter_entity_tags"] = filter_entity_tags

        return self._list_scorecard_outcomes_endpoint.call_with_http_info(**kwargs)

    def list_scorecard_outcomes_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        fields_outcome: Union[str, UnsetType] = unset,
        fields_rule: Union[str, UnsetType] = unset,
        filter_outcome_service_name: Union[str, UnsetType] = unset,
        filter_outcome_state: Union[str, UnsetType] = unset,
        filter_rule_enabled: Union[bool, UnsetType] = unset,
        filter_rule_is_enabled: Union[bool, UnsetType] = unset,
        filter_rule_is_custom: Union[bool, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_level: Union[str, UnsetType] = unset,
        filter_rule_owner: Union[str, UnsetType] = unset,
        filter_rule_scorecard_id: Union[str, UnsetType] = unset,
        filter_campaign_id: Union[str, UnsetType] = unset,
        filter_entity_reference: Union[str, UnsetType] = unset,
        filter_entity_query: Union[str, UnsetType] = unset,
        filter_entity_tags: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[OutcomesResponseDataItem]:
        """List all rule outcomes.

        Provide a paginated version of :meth:`list_scorecard_outcomes`, returning all items.

        :param page_size: Number of outcomes to return, up to 1000.
        :type page_size: int, optional
        :param page_offset: Specific offset to use as the beginning of the returned page.
        :type page_offset: int, optional
        :param include: Comma-separated list of related resources to return in ``included`` : ``rule`` , ``entity`` , ``scorecard`` , and ``execution_state`` (with ``rule`` , the latest evaluation and indexing of each rule). Unknown values are ignored.
        :type include: str, optional
        :param sort: Comma-separated list of fields to sort by: ``entity`` , ``entity.kind`` , ``entity.name`` , ``rule`` , ``rule.name`` , ``source`` , ``state`` , ``created_at`` , ``modified_at`` , or ``modified_by``.
            Prefix a field with ``-`` to sort in descending order. Unknown fields are ignored.
        :type sort: str, optional
        :param fields_outcome: Deprecated. Return only specified values in the outcome attributes.
        :type fields_outcome: str, optional
        :param fields_rule: Return only specified values in the included rule details.
        :type fields_rule: str, optional
        :param filter_outcome_service_name: Deprecated. Filter outcomes on a specific service name. Use ``filter[entity][reference]=service:NAME`` or ``filter[entity][query]`` instead.
        :type filter_outcome_service_name: str, optional
        :param filter_outcome_state: Filter outcomes by state, as a comma-separated list of ``pass`` , ``fail`` , ``skip`` , and ``n/a`` (no data). Other values return 400.
        :type filter_outcome_state: str, optional
        :param filter_rule_enabled: Deprecated. Filter outcomes based on whether a rule is enabled or disabled. Use ``filter[rule][is_enabled]`` instead.
        :type filter_rule_enabled: bool, optional
        :param filter_rule_is_enabled: Filter outcomes on whether their rule is enabled ( ``true`` ) or disabled ( ``false`` ).
        :type filter_rule_is_enabled: bool, optional
        :param filter_rule_is_custom: Filter outcomes on whether their rule is a custom rule ( ``true`` ) or a built-in rule ( ``false`` ).
        :type filter_rule_is_custom: bool, optional
        :param filter_rule_id: Filter outcomes on rule IDs, as a comma-separated list.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Filter outcomes based on rule name.
        :type filter_rule_name: str, optional
        :param filter_rule_level: Filter outcomes on rule levels, as a comma-separated list.
        :type filter_rule_level: str, optional
        :param filter_rule_owner: Filter outcomes on the team handles that own their rule, as a comma-separated list.
        :type filter_rule_owner: str, optional
        :param filter_rule_scorecard_id: Filter outcomes on the scorecards of their rule, as a comma-separated list of scorecard IDs.
        :type filter_rule_scorecard_id: str, optional
        :param filter_campaign_id: Filter outcomes on the campaigns that contain their entity and rule, as a comma-separated list of campaign IDs.
        :type filter_campaign_id: str, optional
        :param filter_entity_reference: Filter outcomes on one entity, as an entity reference such as ``service:my-service``. An invalid reference returns 400.
        :type filter_entity_reference: str, optional
        :param filter_entity_query: Filter outcomes with an entity query, such as ``kind:service AND team:my-team``. An invalid query returns 400.
        :type filter_entity_query: str, optional
        :param filter_entity_tags: Filter outcomes on entity tags, as a comma-separated list. An outcome matches when its entity has any of the tags.
        :type filter_entity_tags: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[OutcomesResponseDataItem]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if include is not unset:
            kwargs["include"] = include

        if sort is not unset:
            kwargs["sort"] = sort

        if fields_outcome is not unset:
            kwargs["fields_outcome"] = fields_outcome

        if fields_rule is not unset:
            kwargs["fields_rule"] = fields_rule

        if filter_outcome_service_name is not unset:
            kwargs["filter_outcome_service_name"] = filter_outcome_service_name

        if filter_outcome_state is not unset:
            kwargs["filter_outcome_state"] = filter_outcome_state

        if filter_rule_enabled is not unset:
            kwargs["filter_rule_enabled"] = filter_rule_enabled

        if filter_rule_is_enabled is not unset:
            kwargs["filter_rule_is_enabled"] = filter_rule_is_enabled

        if filter_rule_is_custom is not unset:
            kwargs["filter_rule_is_custom"] = filter_rule_is_custom

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_level is not unset:
            kwargs["filter_rule_level"] = filter_rule_level

        if filter_rule_owner is not unset:
            kwargs["filter_rule_owner"] = filter_rule_owner

        if filter_rule_scorecard_id is not unset:
            kwargs["filter_rule_scorecard_id"] = filter_rule_scorecard_id

        if filter_campaign_id is not unset:
            kwargs["filter_campaign_id"] = filter_campaign_id

        if filter_entity_reference is not unset:
            kwargs["filter_entity_reference"] = filter_entity_reference

        if filter_entity_query is not unset:
            kwargs["filter_entity_query"] = filter_entity_query

        if filter_entity_tags is not unset:
            kwargs["filter_entity_tags"] = filter_entity_tags

        local_page_size = get_attribute_from_path(kwargs, "page_size", 1000)
        endpoint = self._list_scorecard_outcomes_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_offset_param": "page_offset",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_scorecard_rules(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_enabled: Union[bool, UnsetType] = unset,
        filter_rule_custom: Union[bool, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_description: Union[str, UnsetType] = unset,
        fields_rule: Union[str, UnsetType] = unset,
        fields_scorecard: Union[str, UnsetType] = unset,
    ) -> ListRulesResponse:
        """List all rules.

        Fetch all rules.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_offset: Specific offset to use as the beginning of the returned page.
        :type page_offset: int, optional
        :param include: Comma-separated list of related resources to return in ``included``. Unknown values are ignored.

            * ``scorecard`` : the scorecard of each rule.
            * ``policy_scope`` : the entities each rule applies to.
            * ``policy_scope_diagnostics`` : the parts of a legacy ``scope_query`` that the policy scope cannot express.
            * ``scope`` : the legacy scope of each rule. Use ``policy_scope`` instead.
            * ``template`` : the default DDSQL query of built-in rules.
            * ``execution_state`` : the latest evaluation and indexing of each rule, to know when its outcomes are up to date.
        :type include: str, optional
        :param filter_rule_id: Filter the rules on rule IDs, as a comma-separated list.
        :type filter_rule_id: str, optional
        :param filter_rule_enabled: Filter for enabled rules only.
        :type filter_rule_enabled: bool, optional
        :param filter_rule_custom: Filter for custom rules only.
        :type filter_rule_custom: bool, optional
        :param filter_rule_name: Filter rules on the rule name.
        :type filter_rule_name: str, optional
        :param filter_rule_description: Filter rules on the rule description.
        :type filter_rule_description: str, optional
        :param fields_rule: Return only specific fields in the response for rule attributes.
        :type fields_rule: str, optional
        :param fields_scorecard: Return only specific fields in the included response for scorecard attributes.
        :type fields_scorecard: str, optional
        :rtype: ListRulesResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if include is not unset:
            kwargs["include"] = include

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_enabled is not unset:
            kwargs["filter_rule_enabled"] = filter_rule_enabled

        if filter_rule_custom is not unset:
            kwargs["filter_rule_custom"] = filter_rule_custom

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_description is not unset:
            kwargs["filter_rule_description"] = filter_rule_description

        if fields_rule is not unset:
            kwargs["fields_rule"] = fields_rule

        if fields_scorecard is not unset:
            kwargs["fields_scorecard"] = fields_scorecard

        return self._list_scorecard_rules_endpoint.call_with_http_info(**kwargs)

    def list_scorecard_rules_with_pagination(
        self,
        *,
        page_size: Union[int, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        include: Union[str, UnsetType] = unset,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_enabled: Union[bool, UnsetType] = unset,
        filter_rule_custom: Union[bool, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_description: Union[str, UnsetType] = unset,
        fields_rule: Union[str, UnsetType] = unset,
        fields_scorecard: Union[str, UnsetType] = unset,
    ) -> collections.abc.Iterable[ListRulesResponseDataItem]:
        """List all rules.

        Provide a paginated version of :meth:`list_scorecard_rules`, returning all items.

        :param page_size: Number of items to return per page. The maximum allowed value is 100.
        :type page_size: int, optional
        :param page_offset: Specific offset to use as the beginning of the returned page.
        :type page_offset: int, optional
        :param include: Comma-separated list of related resources to return in ``included``. Unknown values are ignored.

            * ``scorecard`` : the scorecard of each rule.
            * ``policy_scope`` : the entities each rule applies to.
            * ``policy_scope_diagnostics`` : the parts of a legacy ``scope_query`` that the policy scope cannot express.
            * ``scope`` : the legacy scope of each rule. Use ``policy_scope`` instead.
            * ``template`` : the default DDSQL query of built-in rules.
            * ``execution_state`` : the latest evaluation and indexing of each rule, to know when its outcomes are up to date.
        :type include: str, optional
        :param filter_rule_id: Filter the rules on rule IDs, as a comma-separated list.
        :type filter_rule_id: str, optional
        :param filter_rule_enabled: Filter for enabled rules only.
        :type filter_rule_enabled: bool, optional
        :param filter_rule_custom: Filter for custom rules only.
        :type filter_rule_custom: bool, optional
        :param filter_rule_name: Filter rules on the rule name.
        :type filter_rule_name: str, optional
        :param filter_rule_description: Filter rules on the rule description.
        :type filter_rule_description: str, optional
        :param fields_rule: Return only specific fields in the response for rule attributes.
        :type fields_rule: str, optional
        :param fields_scorecard: Return only specific fields in the included response for scorecard attributes.
        :type fields_scorecard: str, optional

        :return: A generator of paginated results.
        :rtype: collections.abc.Iterable[ListRulesResponseDataItem]
        """
        kwargs: Dict[str, Any] = {}
        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if include is not unset:
            kwargs["include"] = include

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_enabled is not unset:
            kwargs["filter_rule_enabled"] = filter_rule_enabled

        if filter_rule_custom is not unset:
            kwargs["filter_rule_custom"] = filter_rule_custom

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_description is not unset:
            kwargs["filter_rule_description"] = filter_rule_description

        if fields_rule is not unset:
            kwargs["fields_rule"] = fields_rule

        if fields_scorecard is not unset:
            kwargs["fields_scorecard"] = fields_scorecard

        local_page_size = get_attribute_from_path(kwargs, "page_size", 10)
        endpoint = self._list_scorecard_rules_endpoint
        set_attribute_from_path(kwargs, "page_size", local_page_size, endpoint.params_map)
        pagination = {
            "limit_value": local_page_size,
            "results_path": "data",
            "page_offset_param": "page_offset",
            "endpoint": endpoint,
            "kwargs": kwargs,
        }
        return endpoint.call_with_http_info_paginated(pagination)

    def list_scorecards(
        self,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        filter_scorecard_id: Union[str, UnsetType] = unset,
        filter_scorecard_name: Union[str, UnsetType] = unset,
        filter_scorecard_description: Union[str, UnsetType] = unset,
    ) -> ListScorecardsResponse:
        """List all scorecards.

        Fetches all scorecards.

        :param page_offset: Offset for pagination.
        :type page_offset: int, optional
        :param page_size: Maximum number of scorecards to return.
        :type page_size: int, optional
        :param filter_scorecard_id: Filter by scorecard ID.
        :type filter_scorecard_id: str, optional
        :param filter_scorecard_name: Filter by scorecard name (partial match).
        :type filter_scorecard_name: str, optional
        :param filter_scorecard_description: Filter by scorecard description (partial match).
        :type filter_scorecard_description: str, optional
        :rtype: ListScorecardsResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if filter_scorecard_id is not unset:
            kwargs["filter_scorecard_id"] = filter_scorecard_id

        if filter_scorecard_name is not unset:
            kwargs["filter_scorecard_name"] = filter_scorecard_name

        if filter_scorecard_description is not unset:
            kwargs["filter_scorecard_description"] = filter_scorecard_description

        return self._list_scorecards_endpoint.call_with_http_info(**kwargs)

    def list_scorecard_scores(
        self,
        aggregation: ScorecardScoresAggregation,
        *,
        filter_rule_id: Union[str, UnsetType] = unset,
        filter_rule_name: Union[str, UnsetType] = unset,
        filter_rule_level: Union[str, UnsetType] = unset,
        filter_rule_scorecard_id: Union[str, UnsetType] = unset,
        filter_rule_is_custom: Union[bool, UnsetType] = unset,
        filter_rule_is_enabled: Union[bool, UnsetType] = unset,
        filter_rule_owner: Union[str, UnsetType] = unset,
        filter_campaign_id: Union[str, UnsetType] = unset,
        filter_entity_reference: Union[str, UnsetType] = unset,
        filter_entity_query: Union[str, UnsetType] = unset,
        filter_entity_tags: Union[str, UnsetType] = unset,
        fields_score: Union[str, UnsetType] = unset,
        sort: Union[str, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> ListScorecardScoresResponse:
        """List all scores.

        Returns a list of scorecard scores for each aggregation type, with score breakdowns.

        :param aggregation: The type of scores being requested.
        :type aggregation: ScorecardScoresAggregation
        :param filter_rule_id: Filter scores by rule ID(s), comma-separated.
        :type filter_rule_id: str, optional
        :param filter_rule_name: Filter scores by rule name.
        :type filter_rule_name: str, optional
        :param filter_rule_level: Filter scores by rule level(s), comma-separated.
        :type filter_rule_level: str, optional
        :param filter_rule_scorecard_id: Filter scores by scorecard ID(s), comma-separated.
        :type filter_rule_scorecard_id: str, optional
        :param filter_rule_is_custom: Filter scores to show only custom rules.
        :type filter_rule_is_custom: bool, optional
        :param filter_rule_is_enabled: Filter scores to show only enabled rules.
        :type filter_rule_is_enabled: bool, optional
        :param filter_rule_owner: Filter scores by the team handles that own the rules, comma-separated.
        :type filter_rule_owner: str, optional
        :param filter_campaign_id: Filter scores to the entities and rules of these campaigns, as a comma-separated list of campaign IDs.
        :type filter_campaign_id: str, optional
        :param filter_entity_reference: Filter scores to one entity, as an entity reference such as ``service:my-service``. An invalid reference returns 400.
        :type filter_entity_reference: str, optional
        :param filter_entity_query: Filter scores with an entity query, such as ``kind:service AND team:my-team``. Use it for entity tags, facets, negations, and wildcards. An invalid query returns 400.
        :type filter_entity_query: str, optional
        :param filter_entity_tags: Filter scores on entity tags, as a comma-separated list. An entity matches when it has any of the tags.
        :type filter_entity_tags: str, optional
        :param fields_score: Sparse fieldset for scores: return only these score attributes. ``level`` (with ``by-entity`` ) adds the rule level, and ``total_entities`` (with ``by-team`` ) adds the number of entities. Requesting both returns 400.
        :type fields_score: str, optional
        :param sort: Comma-separated list of fields to sort by: ``score`` , ``id`` , ``count`` (the denominator), ``total_fail`` , or ``entity_name`` (with ``by-entity`` only).
            Prefix a field with ``-`` to sort in descending order. Other fields are ignored.
        :type sort: str, optional
        :param page_offset: Offset for pagination.
        :type page_offset: int, optional
        :param page_size: Number of scores to return, up to 10,000. Larger values are lowered to 10,000.
        :type page_size: int, optional
        :param page_limit: Deprecated. Number of scores to return, up to 10,000. Use ``page[size]`` instead.
        :type page_limit: int, optional
        :rtype: ListScorecardScoresResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["aggregation"] = aggregation

        if filter_rule_id is not unset:
            kwargs["filter_rule_id"] = filter_rule_id

        if filter_rule_name is not unset:
            kwargs["filter_rule_name"] = filter_rule_name

        if filter_rule_level is not unset:
            kwargs["filter_rule_level"] = filter_rule_level

        if filter_rule_scorecard_id is not unset:
            kwargs["filter_rule_scorecard_id"] = filter_rule_scorecard_id

        if filter_rule_is_custom is not unset:
            kwargs["filter_rule_is_custom"] = filter_rule_is_custom

        if filter_rule_is_enabled is not unset:
            kwargs["filter_rule_is_enabled"] = filter_rule_is_enabled

        if filter_rule_owner is not unset:
            kwargs["filter_rule_owner"] = filter_rule_owner

        if filter_campaign_id is not unset:
            kwargs["filter_campaign_id"] = filter_campaign_id

        if filter_entity_reference is not unset:
            kwargs["filter_entity_reference"] = filter_entity_reference

        if filter_entity_query is not unset:
            kwargs["filter_entity_query"] = filter_entity_query

        if filter_entity_tags is not unset:
            kwargs["filter_entity_tags"] = filter_entity_tags

        if fields_score is not unset:
            kwargs["fields_score"] = fields_score

        if sort is not unset:
            kwargs["sort"] = sort

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_size is not unset:
            kwargs["page_size"] = page_size

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_scorecard_scores_endpoint.call_with_http_info(**kwargs)

    def unlink_workflow_from_scorecard_rule(
        self,
        rule_id: str,
    ) -> None:
        """Unlink the workflow from a rule.

        Removes the link between a rule and its workflow. The workflow itself is not changed and keeps running on its own trigger.
        Returns 204 also when no workflow is linked.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        return self._unlink_workflow_from_scorecard_rule_endpoint.call_with_http_info(**kwargs)

    def update_scorecard_campaign(
        self,
        campaign_id: str,
        body: UpdateCampaignRequest,
    ) -> CampaignResponse:
        """Update a campaign.

        Updates an existing campaign, selected by ID or key: a ``campaign_id`` that is a UUID is read as the campaign ID; any other value is read as the campaign key.
        The update replaces the campaign; see the request attributes for the fields that are required or cleared. The ID and the key of a campaign cannot be changed.

        :param campaign_id: Campaign ID or key.
        :type campaign_id: str
        :param body: Campaign data.
        :type body: UpdateCampaignRequest
        :rtype: CampaignResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["campaign_id"] = campaign_id

        kwargs["body"] = body

        return self._update_scorecard_campaign_endpoint.call_with_http_info(**kwargs)

    def update_scorecard_outcomes(
        self,
        body: UpdateOutcomesAsyncRequest,
    ) -> None:
        """Update Scorecard outcomes.

        Updates multiple scorecard rule outcomes in a single batched request.

        :param body: Set of scorecard outcomes.
        :type body: UpdateOutcomesAsyncRequest
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._update_scorecard_outcomes_endpoint.call_with_http_info(**kwargs)

    def update_scorecard_rule(
        self,
        rule_id: str,
        body: UpdateRuleRequest,
    ) -> UpdateRuleResponse:
        """Update an existing scorecard rule.

        Updates an existing rule. The update replaces the rule: an omitted ``description`` , ``owner`` , or scope is cleared, and an omitted ``enabled`` becomes ``true``.
        An omitted ``level`` is kept, and omitting both ``policy_type`` and ``policy_definition`` keeps the stored policy.
        For a rule defined in a Git repository, the policy and scope in the request are ignored.
        A rule name already used in the organization, an unknown ``scorecard_id`` , or an invalid DDSQL query returns 400. For an invalid query, the ``code`` field of the error in the raw response body is the reason, such as ``invalid_syntax`` or ``missing_columns``.

        :param rule_id: The ID of the rule.
        :type rule_id: str
        :param body: Rule attributes.
        :type body: UpdateRuleRequest
        :rtype: UpdateRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["rule_id"] = rule_id

        kwargs["body"] = body

        return self._update_scorecard_rule_endpoint.call_with_http_info(**kwargs)
