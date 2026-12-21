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
from datadog_api_client.v2.model.error_tracking_skip_reasons_response import ErrorTrackingSkipReasonsResponse
from datadog_api_client.v2.model.error_tracking_ingestion_source import ErrorTrackingIngestionSource
from datadog_api_client.v2.model.error_tracking_ingestion_summary_response import ErrorTrackingIngestionSummaryResponse
from datadog_api_client.v2.model.issues_search_response import IssuesSearchResponse
from datadog_api_client.v2.model.search_issues_include_query_parameter_item import SearchIssuesIncludeQueryParameterItem
from datadog_api_client.v2.model.issues_search_request import IssuesSearchRequest
from datadog_api_client.v2.model.issue_response import IssueResponse
from datadog_api_client.v2.model.get_issue_include_query_parameter_item import GetIssueIncludeQueryParameterItem
from datadog_api_client.v2.model.issue_sample_bias import IssueSampleBias
from datadog_api_client.v2.model.issue_update_assignee_request import IssueUpdateAssigneeRequest
from datadog_api_client.v2.model.issue_impact_response import IssueImpactResponse
from datadog_api_client.v2.model.issue_impacted_accounts_response import IssueImpactedAccountsResponse
from datadog_api_client.v2.model.issue_impacted_users_response import IssueImpactedUsersResponse
from datadog_api_client.v2.model.issue_snooze_request import IssueSnoozeRequest
from datadog_api_client.v2.model.issue_update_state_request import IssueUpdateStateRequest
from datadog_api_client.v2.model.issue_add_team_owner_request import IssueAddTeamOwnerRequest


class ErrorTrackingApi:
    """
    View and manage issues within Error Tracking. See the `Error Tracking page <https://docs.datadoghq.com/error_tracking/>`_ for more information.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._add_error_tracking_issue_team_owner_endpoint = _Endpoint(
            settings={
                "response_type": (IssueResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/team_owners",
                "operation_id": "add_error_tracking_issue_team_owner",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (IssueAddTeamOwnerRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_issue_assignee_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/assignee",
                "operation_id": "delete_issue_assignee",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._get_error_tracking_ingestion_summary_endpoint = _Endpoint(
            settings={
                "response_type": (ErrorTrackingIngestionSummaryResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/ingestion/summary",
                "operation_id": "get_error_tracking_ingestion_summary",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "filter_query": {
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_source": {
                    "openapi_types": ([ErrorTrackingIngestionSource],),
                    "attribute": "filter[source]",
                    "location": "query",
                    "collection_format": "csv",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_error_tracking_issue_impacted_accounts_endpoint = _Endpoint(
            settings={
                "response_type": (IssueImpactedAccountsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/impact/accounts",
                "operation_id": "get_error_tracking_issue_impacted_accounts",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "filter_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "filter_query": {
                    "validation": {
                        "max_length": 4096,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_segment_ids": {
                    "validation": {
                        "max_items": 10,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[segment_ids]",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_segment_names": {
                    "validation": {
                        "max_items": 10,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[segment_names]",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_segment_only": {
                    "openapi_types": (bool,),
                    "attribute": "filter[segment_only]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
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

        self._get_error_tracking_issue_impacted_users_endpoint = _Endpoint(
            settings={
                "response_type": (IssueImpactedUsersResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/impact/users",
                "operation_id": "get_error_tracking_issue_impacted_users",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "filter_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
                "filter_query": {
                    "validation": {
                        "max_length": 4096,
                    },
                    "openapi_types": (str,),
                    "attribute": "filter[query]",
                    "location": "query",
                },
                "filter_segment_ids": {
                    "validation": {
                        "max_items": 10,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[segment_ids]",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_segment_names": {
                    "validation": {
                        "max_items": 10,
                    },
                    "openapi_types": ([str],),
                    "attribute": "filter[segment_names]",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_segment_only": {
                    "openapi_types": (bool,),
                    "attribute": "filter[segment_only]",
                    "location": "query",
                },
                "page_size": {
                    "validation": {
                        "inclusive_maximum": 10000,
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

        self._get_issue_endpoint = _Endpoint(
            settings={
                "response_type": (IssueResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}",
                "operation_id": "get_issue",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "include": {
                    "openapi_types": ([GetIssueIncludeQueryParameterItem],),
                    "attribute": "include",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_samples_biases": {
                    "openapi_types": ([IssueSampleBias],),
                    "attribute": "filter[samples.biases]",
                    "location": "query",
                    "collection_format": "csv",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_issue_impact_endpoint = _Endpoint(
            settings={
                "response_type": (IssueImpactResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/impact",
                "operation_id": "get_issue_impact",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "filter_from": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[from]",
                    "location": "query",
                },
                "filter_to": {
                    "required": True,
                    "openapi_types": (int,),
                    "attribute": "filter[to]",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_error_tracking_skip_reasons_endpoint = _Endpoint(
            settings={
                "response_type": (ErrorTrackingSkipReasonsResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/ingestion/skip_reasons",
                "operation_id": "list_error_tracking_skip_reasons",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "filter_id": {
                    "openapi_types": ([str],),
                    "attribute": "filter[id]",
                    "location": "query",
                    "collection_format": "csv",
                },
                "filter_source": {
                    "openapi_types": ([ErrorTrackingIngestionSource],),
                    "attribute": "filter[source]",
                    "location": "query",
                    "collection_format": "csv",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._remove_error_tracking_issue_team_owner_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/team_owners/{team_id}",
                "operation_id": "remove_error_tracking_issue_team_owner",
                "http_method": "DELETE",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "team_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "team_id",
                    "location": "path",
                },
            },
            headers_map={
                "accept": ["*/*"],
            },
            api_client=api_client,
        )

        self._search_issues_endpoint = _Endpoint(
            settings={
                "response_type": (IssuesSearchResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/search",
                "operation_id": "search_issues",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "include": {
                    "openapi_types": ([SearchIssuesIncludeQueryParameterItem],),
                    "attribute": "include",
                    "location": "query",
                    "collection_format": "csv",
                },
                "body": {
                    "required": True,
                    "openapi_types": (IssuesSearchRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._snooze_issue_endpoint = _Endpoint(
            settings={
                "response_type": (IssueResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/snooze",
                "operation_id": "snooze_issue",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (IssueSnoozeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_issue_assignee_endpoint = _Endpoint(
            settings={
                "response_type": (IssueResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/assignee",
                "operation_id": "update_issue_assignee",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (IssueUpdateAssigneeRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_issue_state_endpoint = _Endpoint(
            settings={
                "response_type": (IssueResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/error-tracking/issues/{issue_id}/state",
                "operation_id": "update_issue_state",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "issue_id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "issue_id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (IssueUpdateStateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def add_error_tracking_issue_team_owner(
        self,
        issue_id: str,
        body: IssueAddTeamOwnerRequest,
    ) -> IssueResponse:
        """Add a team owner to an issue.

        Add a team as an owner of an issue by ``issue_id`` , with the ``manual`` reason. Adding a team that already owns the
        issue keeps its current reason. The response includes the issue's team owners.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param body: Team to add as an owner of the issue.
        :type body: IssueAddTeamOwnerRequest
        :rtype: IssueResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["body"] = body

        return self._add_error_tracking_issue_team_owner_endpoint.call_with_http_info(**kwargs)

    def delete_issue_assignee(
        self,
        issue_id: str,
    ) -> None:
        """Remove the assignee of an issue.

        Remove the assignee of an issue by ``issue_id``.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        return self._delete_issue_assignee_endpoint.call_with_http_info(**kwargs)

    def get_error_tracking_ingestion_summary(
        self,
        filter_from: int,
        filter_to: int,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_source: Union[List[ErrorTrackingIngestionSource], UnsetType] = unset,
    ) -> ErrorTrackingIngestionSummaryResponse:
        """Get the Error Tracking ingestion summary.

        Get counts of tracked and skipped errors per source over a time window, along with top breakdowns and event
        search queries for each entry.
        The response omits sources that you don't have read access to.

        :param filter_from: Start of the time window, in milliseconds since the Unix epoch. Must be before ``filter[to]``.
        :type filter_from: int
        :param filter_to: End of the time window, in milliseconds since the Unix epoch.
        :type filter_to: int
        :param filter_query: Event search query to scope the ingestion summary.
        :type filter_query: str, optional
        :param filter_source: Comma-separated list of sources to include. Allowed values are ``apm`` , ``logs`` , ``rum`` , and ``llmobs``.
        :type filter_source: [ErrorTrackingIngestionSource], optional
        :rtype: ErrorTrackingIngestionSummaryResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["filter_from"] = filter_from

        kwargs["filter_to"] = filter_to

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_source is not unset:
            kwargs["filter_source"] = filter_source

        return self._get_error_tracking_ingestion_summary_endpoint.call_with_http_info(**kwargs)

    def get_error_tracking_issue_impacted_accounts(
        self,
        issue_id: str,
        filter_from: int,
        filter_to: int,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_segment_ids: Union[List[str], UnsetType] = unset,
        filter_segment_names: Union[List[str], UnsetType] = unset,
        filter_segment_only: Union[bool, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> IssueImpactedAccountsResponse:
        """Get the accounts affected by an issue.

        Get the accounts affected by an issue over a time window, most errors first, and the impact on the requested
        Product Analytics account segments.
        Returns 400 for a missing or invalid time window, or an invalid filter or ``page[size]``. Returns 403 if the
        caller lacks the ``error_tracking_read`` or ``rum_apps_read`` permission, or does not have access to the issue's
        data. Returns 404 if the issue doesn't exist.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param filter_from: Start of the time window, inclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[from]`` is rounded down to the second. Must be in an earlier second than ``filter[to]`` ,
            otherwise the request returns 400.
        :type filter_from: int
        :param filter_to: End of the time window, exclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[to]`` is rounded down to the second. To include the issue's latest error, use its ``last_seen``
            plus 1000.
        :type filter_to: int
        :param filter_query: Error search query that narrows the issue's errors. Only matching errors are counted. Parentheses must be
            balanced.
        :type filter_query: str, optional
        :param filter_segment_ids: Comma-separated list of Product Analytics segment IDs to count the impact on. Up to 10 segments in total with
            ``filter[segment_names]``. Segments that aren't enabled in the organization for the requested entity are
            ignored.
        :type filter_segment_ids: [str], optional
        :param filter_segment_names: Comma-separated list of Product Analytics segment names to count the impact on, case-insensitive. Up to 10
            segments in total with ``filter[segment_ids]``.
        :type filter_segment_names: [str], optional
        :param filter_segment_only: Whether to list only the entries that belong to at least one requested segment. Without requested segments,
            no entries are listed.
        :type filter_segment_only: bool, optional
        :param page_size: Maximum number of most affected entries to list. Entries of the requested segments can be listed in addition:
            see ``accounts`` and ``users`` in the response.
        :type page_size: int, optional
        :rtype: IssueImpactedAccountsResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["filter_from"] = filter_from

        kwargs["filter_to"] = filter_to

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_segment_ids is not unset:
            kwargs["filter_segment_ids"] = filter_segment_ids

        if filter_segment_names is not unset:
            kwargs["filter_segment_names"] = filter_segment_names

        if filter_segment_only is not unset:
            kwargs["filter_segment_only"] = filter_segment_only

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._get_error_tracking_issue_impacted_accounts_endpoint.call_with_http_info(**kwargs)

    def get_error_tracking_issue_impacted_users(
        self,
        issue_id: str,
        filter_from: int,
        filter_to: int,
        *,
        filter_query: Union[str, UnsetType] = unset,
        filter_segment_ids: Union[List[str], UnsetType] = unset,
        filter_segment_names: Union[List[str], UnsetType] = unset,
        filter_segment_only: Union[bool, UnsetType] = unset,
        page_size: Union[int, UnsetType] = unset,
    ) -> IssueImpactedUsersResponse:
        """Get the users affected by an issue.

        Get the users affected by an issue over a time window, most errors first, and the impact on the requested
        Product Analytics user segments.
        Returns 400 for a missing or invalid time window, or an invalid filter or ``page[size]``. Returns 403 if the
        caller lacks the ``error_tracking_read`` or ``rum_apps_read`` permission, or does not have access to the issue's
        data. Returns 404 if the issue doesn't exist.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param filter_from: Start of the time window, inclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[from]`` is rounded down to the second. Must be in an earlier second than ``filter[to]`` ,
            otherwise the request returns 400.
        :type filter_from: int
        :param filter_to: End of the time window, exclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[to]`` is rounded down to the second. To include the issue's latest error, use its ``last_seen``
            plus 1000.
        :type filter_to: int
        :param filter_query: Error search query that narrows the issue's errors. Only matching errors are counted. Parentheses must be
            balanced.
        :type filter_query: str, optional
        :param filter_segment_ids: Comma-separated list of Product Analytics segment IDs to count the impact on. Up to 10 segments in total with
            ``filter[segment_names]``. Segments that aren't enabled in the organization for the requested entity are
            ignored.
        :type filter_segment_ids: [str], optional
        :param filter_segment_names: Comma-separated list of Product Analytics segment names to count the impact on, case-insensitive. Up to 10
            segments in total with ``filter[segment_ids]``.
        :type filter_segment_names: [str], optional
        :param filter_segment_only: Whether to list only the entries that belong to at least one requested segment. Without requested segments,
            no entries are listed.
        :type filter_segment_only: bool, optional
        :param page_size: Maximum number of most affected entries to list. Entries of the requested segments can be listed in addition:
            see ``accounts`` and ``users`` in the response.
        :type page_size: int, optional
        :rtype: IssueImpactedUsersResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["filter_from"] = filter_from

        kwargs["filter_to"] = filter_to

        if filter_query is not unset:
            kwargs["filter_query"] = filter_query

        if filter_segment_ids is not unset:
            kwargs["filter_segment_ids"] = filter_segment_ids

        if filter_segment_names is not unset:
            kwargs["filter_segment_names"] = filter_segment_names

        if filter_segment_only is not unset:
            kwargs["filter_segment_only"] = filter_segment_only

        if page_size is not unset:
            kwargs["page_size"] = page_size

        return self._get_error_tracking_issue_impacted_users_endpoint.call_with_http_info(**kwargs)

    def get_issue(
        self,
        issue_id: str,
        *,
        include: Union[List[GetIssueIncludeQueryParameterItem], UnsetType] = unset,
        filter_samples_biases: Union[List[IssueSampleBias], UnsetType] = unset,
    ) -> IssueResponse:
        """Get the details of an error tracking issue.

        Retrieve the full details for a specific error tracking issue, including attributes and relationships.
        Returns 403 if the caller lacks the ``error_tracking_read`` permission or does not have access to the issue's data.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param include: Comma-separated list of relationship objects that should be included in the response.
            Possible values are ``assignee`` , ``bits_investigation`` , ``case`` , ``lifecycle`` , ``pull_requests`` , ``samples`` ,
            ``team_owners`` , and ``watches``.
            Values must not contain spaces. ``case`` and ``assignee`` return nothing, without an error, if the caller lacks the ``cases_read`` permission.
            ``case`` doesn't include the case's comments: read them with the Case Management ``ListCaseTimeline`` endpoint, using the case ID.
        :type include: [GetIssueIncludeQueryParameterItem], optional
        :param filter_samples_biases: Comma-separated list of biases used to pick the samples returned with ``include=samples``.
            Requires ``include=samples``. Defaults to all biases.
        :type filter_samples_biases: [IssueSampleBias], optional
        :rtype: IssueResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        if include is not unset:
            kwargs["include"] = include

        if filter_samples_biases is not unset:
            kwargs["filter_samples_biases"] = filter_samples_biases

        return self._get_issue_endpoint.call_with_http_info(**kwargs)

    def get_issue_impact(
        self,
        issue_id: str,
        filter_from: int,
        filter_to: int,
    ) -> IssueImpactResponse:
        """Get the impact of an error tracking issue.

        Get an issue's impact over a time window: its error counts by source, and the users, sessions, accounts,
        RUM views, and endpoints it affects most.
        Returns 403 if the caller lacks the ``error_tracking_read`` permission or does not have access to the issue's
        data.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param filter_from: Start of the time window, inclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[from]`` is rounded down to the second. Must be in an earlier second than ``filter[to]`` ,
            otherwise the request returns 400.
        :type filter_from: int
        :param filter_to: End of the time window, exclusive, in milliseconds since the Unix epoch. The window is evaluated in whole
            seconds: ``filter[to]`` is rounded down to the second. To include the issue's latest error, use its ``last_seen``
            plus 1000.
        :type filter_to: int
        :rtype: IssueImpactResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["filter_from"] = filter_from

        kwargs["filter_to"] = filter_to

        return self._get_issue_impact_endpoint.call_with_http_info(**kwargs)

    def list_error_tracking_skip_reasons(
        self,
        *,
        filter_id: Union[List[str], UnsetType] = unset,
        filter_source: Union[List[ErrorTrackingIngestionSource], UnsetType] = unset,
    ) -> ErrorTrackingSkipReasonsResponse:
        """List Error Tracking skip reasons.

        List the reasons Error Tracking can skip errors. Each skip reason includes its category, severity, the settings page
        where it's managed, and per-source explanations, resolutions, and links.

        :param filter_id: Comma-separated list of skip reason IDs to return.
        :type filter_id: [str], optional
        :param filter_source: Comma-separated list of sources to include. Allowed values are ``apm`` , ``logs`` , ``rum`` , and ``llmobs``.
        :type filter_source: [ErrorTrackingIngestionSource], optional
        :rtype: ErrorTrackingSkipReasonsResponse
        """
        kwargs: Dict[str, Any] = {}
        if filter_id is not unset:
            kwargs["filter_id"] = filter_id

        if filter_source is not unset:
            kwargs["filter_source"] = filter_source

        return self._list_error_tracking_skip_reasons_endpoint.call_with_http_info(**kwargs)

    def remove_error_tracking_issue_team_owner(
        self,
        issue_id: str,
        team_id: str,
    ) -> None:
        """Remove a team owner from an issue.

        Remove a team from the owners of an issue by ``issue_id`` and ``team_id`` , whatever its ownership reason. Automatic
        ownership does not add the team back. Removing a team that does not own the issue succeeds.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param team_id: ID of the team to remove from the issue's owners.
        :type team_id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["team_id"] = team_id

        return self._remove_error_tracking_issue_team_owner_endpoint.call_with_http_info(**kwargs)

    def search_issues(
        self,
        body: IssuesSearchRequest,
        *,
        include: Union[List[SearchIssuesIncludeQueryParameterItem], UnsetType] = unset,
    ) -> IssuesSearchResponse:
        """Search error tracking issues.

        Search issues endpoint allows you to programmatically search for issues within your organization. This endpoint returns a list of issues that match a given search query, following the event search syntax. The search results are limited to a maximum of 100 issues per issue state.
        Returns 400 if neither ``track`` nor ``persona`` is specified, or if a ``team_ids`` value does not match an existing team.

        :param body: Search issues request payload.
        :type body: IssuesSearchRequest
        :param include: Comma-separated list of relationship objects that should be included in the response. Possible values are
            ``issue`` , ``issue.assignee`` , ``issue.bits_investigation`` , ``issue.case`` , ``issue.impacted_sessions`` ,
            ``issue.impacted_users`` , ``issue.pull_requests`` , ``issue.team_owners`` , and ``issue.watches``.
            Search results don't include curated samples.
        :type include: [SearchIssuesIncludeQueryParameterItem], optional
        :rtype: IssuesSearchResponse
        """
        kwargs: Dict[str, Any] = {}
        if include is not unset:
            kwargs["include"] = include

        kwargs["body"] = body

        return self._search_issues_endpoint.call_with_http_info(**kwargs)

    def snooze_issue(
        self,
        issue_id: str,
        body: IssueSnoozeRequest,
    ) -> IssueResponse:
        """Snooze an issue.

        Snooze an issue by ``issue_id`` : move it to ``IGNORED`` until a condition is met, then back to ``OPEN``.
        The condition can be a number of occurrences, a number of distinct values of an attribute such as ``@usr.id`` ,
        an elapsed time, or any or all of several conditions.
        Snoozing an issue that is already snoozed replaces its snooze. Updating the state of the issue with
        ``UpdateIssueState`` cancels the snooze.
        The response includes the watch that reopens the issue.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param body: Snooze issue request payload.
        :type body: IssueSnoozeRequest
        :rtype: IssueResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["body"] = body

        return self._snooze_issue_endpoint.call_with_http_info(**kwargs)

    def update_issue_assignee(
        self,
        issue_id: str,
        body: IssueUpdateAssigneeRequest,
    ) -> IssueResponse:
        """Update the assignee of an issue.

        Update the assignee of an issue by ``issue_id``.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param body: Update issue assignee request payload.
        :type body: IssueUpdateAssigneeRequest
        :rtype: IssueResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["body"] = body

        return self._update_issue_assignee_endpoint.call_with_http_info(**kwargs)

    def update_issue_state(
        self,
        issue_id: str,
        body: IssueUpdateStateRequest,
    ) -> IssueResponse:
        """Update the state of an issue.

        Update the state of an issue by ``issue_id``. Use this endpoint to move an issue between states such as ``OPEN`` , ``RESOLVED`` , or ``IGNORED``.

        :param issue_id: The identifier of the issue.
        :type issue_id: str
        :param body: Update issue state request payload.
        :type body: IssueUpdateStateRequest
        :rtype: IssueResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["issue_id"] = issue_id

        kwargs["body"] = body

        return self._update_issue_state_endpoint.call_with_http_info(**kwargs)
