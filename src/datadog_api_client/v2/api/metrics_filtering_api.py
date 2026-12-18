# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union

from datadog_api_client.api_client import ApiClient, Endpoint as _Endpoint
from datadog_api_client.configuration import Configuration
from datadog_api_client.model_utils import (
    UnsetType,
    unset,
)
from datadog_api_client.v2.model.metric_agent_filtering_entry_list_response import MetricAgentFilteringEntryListResponse
from datadog_api_client.v2.model.metric_agent_filtering_entry_type import MetricAgentFilteringEntryType
from datadog_api_client.v2.model.metric_filtering_entry_sort import MetricFilteringEntrySort
from datadog_api_client.v2.model.metric_agent_filtering_rule_list_response import MetricAgentFilteringRuleListResponse
from datadog_api_client.v2.model.metric_filtering_rule_sort import MetricFilteringRuleSort
from datadog_api_client.v2.model.metric_agent_filtering_rule_mutation_response import (
    MetricAgentFilteringRuleMutationResponse,
)
from datadog_api_client.v2.model.metric_agent_filtering_rule_create_request import MetricAgentFilteringRuleCreateRequest
from datadog_api_client.v2.model.metric_agent_filtering_rule_response import MetricAgentFilteringRuleResponse
from datadog_api_client.v2.model.metric_agent_filtering_rule_update_request import MetricAgentFilteringRuleUpdateRequest
from datadog_api_client.v2.model.metric_agent_filtering_rule_replace_request import (
    MetricAgentFilteringRuleReplaceRequest,
)
from datadog_api_client.v2.model.metric_filtering_rule_list_response import MetricFilteringRuleListResponse
from datadog_api_client.v2.model.metric_server_filtering_entry_list_response import (
    MetricServerFilteringEntryListResponse,
)
from datadog_api_client.v2.model.metric_server_filtering_entry_type import MetricServerFilteringEntryType
from datadog_api_client.v2.model.metric_server_filtering_rule_list_response import MetricServerFilteringRuleListResponse
from datadog_api_client.v2.model.metric_server_filtering_rule_mutation_response import (
    MetricServerFilteringRuleMutationResponse,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_create_request import (
    MetricServerFilteringRuleCreateRequest,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_response import MetricServerFilteringRuleResponse
from datadog_api_client.v2.model.metric_server_filtering_rule_update_request import (
    MetricServerFilteringRuleUpdateRequest,
)
from datadog_api_client.v2.model.metric_server_filtering_rule_replace_request import (
    MetricServerFilteringRuleReplaceRequest,
)


class MetricsFilteringApi:
    """
    Manage Agent and Server metric filtering rules, which drop unwanted metrics at the Datadog Agent
    or during server-side ingestion, and inspect their filtered metric entries.
    """

    def __init__(self, api_client=None):
        if api_client is None:
            api_client = ApiClient(Configuration())
        self.api_client = api_client

        self._create_agent_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules",
                "operation_id": "create_agent_filtering_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MetricAgentFilteringRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._create_server_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules",
                "operation_id": "create_server_filtering_rule",
                "http_method": "POST",
                "version": "v2",
            },
            params_map={
                "body": {
                    "required": True,
                    "openapi_types": (MetricServerFilteringRuleCreateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._delete_agent_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules/{id}",
                "operation_id": "delete_agent_filtering_rule",
                "http_method": "DELETE",
                "version": "v2",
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

        self._delete_server_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": None,
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules/{id}",
                "operation_id": "delete_server_filtering_rule",
                "http_method": "DELETE",
                "version": "v2",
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

        self._get_agent_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules/{id}",
                "operation_id": "get_agent_filtering_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_type": {
                    "openapi_types": (MetricAgentFilteringEntryType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (MetricFilteringEntrySort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._get_server_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringRuleResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules/{id}",
                "operation_id": "get_server_filtering_rule",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_type": {
                    "openapi_types": (MetricServerFilteringEntryType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (MetricFilteringEntrySort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_agent_filtering_entries_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringEntryListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-entries",
                "operation_id": "list_agent_filtering_entries",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_type": {
                    "openapi_types": (MetricAgentFilteringEntryType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (MetricFilteringEntrySort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_agent_filtering_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules",
                "operation_id": "list_agent_filtering_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "sort": {
                    "openapi_types": (MetricFilteringRuleSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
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

        self._list_filtering_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MetricFilteringRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/filtering-rules",
                "operation_id": "list_filtering_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "sort": {
                    "openapi_types": (MetricFilteringRuleSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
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

        self._list_server_filtering_entries_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringEntryListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-entries",
                "operation_id": "list_server_filtering_entries",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[limit]",
                    "location": "query",
                },
                "filter_search": {
                    "openapi_types": (str,),
                    "attribute": "filter[search]",
                    "location": "query",
                },
                "filter_type": {
                    "openapi_types": (MetricServerFilteringEntryType,),
                    "attribute": "filter[type]",
                    "location": "query",
                },
                "sort": {
                    "openapi_types": (MetricFilteringEntrySort,),
                    "attribute": "sort",
                    "location": "query",
                },
            },
            headers_map={
                "accept": ["application/json"],
            },
            api_client=api_client,
        )

        self._list_server_filtering_rules_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringRuleListResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules",
                "operation_id": "list_server_filtering_rules",
                "http_method": "GET",
                "version": "v2",
            },
            params_map={
                "sort": {
                    "openapi_types": (MetricFilteringRuleSort,),
                    "attribute": "sort",
                    "location": "query",
                },
                "page_offset": {
                    "validation": {
                        "inclusive_minimum": 0,
                    },
                    "openapi_types": (int,),
                    "attribute": "page[offset]",
                    "location": "query",
                },
                "page_limit": {
                    "validation": {
                        "inclusive_maximum": 50000,
                        "inclusive_minimum": 1,
                    },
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

        self._update_agent_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules/{id}",
                "operation_id": "update_agent_filtering_rule",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricAgentFilteringRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_agent_filtering_rule_entries_endpoint = _Endpoint(
            settings={
                "response_type": (MetricAgentFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/agent-filtering-rules/{id}",
                "operation_id": "update_agent_filtering_rule_entries",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricAgentFilteringRuleReplaceRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_server_filtering_rule_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules/{id}",
                "operation_id": "update_server_filtering_rule",
                "http_method": "PATCH",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricServerFilteringRuleUpdateRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

        self._update_server_filtering_rule_entries_endpoint = _Endpoint(
            settings={
                "response_type": (MetricServerFilteringRuleMutationResponse,),
                "auth": ["apiKeyAuth", "appKeyAuth", "AuthZ"],
                "endpoint_path": "/api/v2/metrics/server-filtering-rules/{id}",
                "operation_id": "update_server_filtering_rule_entries",
                "http_method": "PUT",
                "version": "v2",
            },
            params_map={
                "id": {
                    "required": True,
                    "openapi_types": (str,),
                    "attribute": "id",
                    "location": "path",
                },
                "body": {
                    "required": True,
                    "openapi_types": (MetricServerFilteringRuleReplaceRequest,),
                    "location": "body",
                },
            },
            headers_map={"accept": ["application/json"], "content_type": ["application/json"]},
            api_client=api_client,
        )

    def create_agent_filtering_rule(
        self,
        body: MetricAgentFilteringRuleCreateRequest,
    ) -> MetricAgentFilteringRuleMutationResponse:
        """Create an Agent filtering rule.

        Create one Agent filtering rule. Prefix ( ``metric_agent_filtering_prefixes`` ) and except-prefix ( ``metric_agent_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed. Exact metric name entries ( ``metric_agent_filtering_metric_names`` , ``metric_agent_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :type body: MetricAgentFilteringRuleCreateRequest
        :rtype: MetricAgentFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_agent_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def create_server_filtering_rule(
        self,
        body: MetricServerFilteringRuleCreateRequest,
    ) -> MetricServerFilteringRuleMutationResponse:
        """Create a Server filtering rule.

        Create one Server filtering rule. Prefix ( ``metric_server_filtering_prefixes`` ) and except-prefix ( ``metric_server_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed. Exact metric name entries ( ``metric_server_filtering_metric_names`` , ``metric_server_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :type body: MetricServerFilteringRuleCreateRequest
        :rtype: MetricServerFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["body"] = body

        return self._create_server_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def delete_agent_filtering_rule(
        self,
        id: str,
    ) -> None:
        """Delete an Agent filtering rule.

        Delete one Agent filtering rule.

        :param id: Filtering rule ID.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_agent_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def delete_server_filtering_rule(
        self,
        id: str,
    ) -> None:
        """Delete a Server filtering rule.

        Delete one Server filtering rule.

        :param id: Filtering rule ID.
        :type id: str
        :rtype: None
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        return self._delete_server_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def get_agent_filtering_rule(
        self,
        id: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_type: Union[MetricAgentFilteringEntryType, UnsetType] = unset,
        sort: Union[MetricFilteringEntrySort, UnsetType] = unset,
    ) -> MetricAgentFilteringRuleResponse:
        """Get an Agent filtering rule.

        Get one Agent filtering rule: a page of its entries, with the rule in meta.

        :param id: Filtering rule ID.
        :type id: str
        :param page_offset: Offset of the first entry to return.
        :type page_offset: int, optional
        :param page_limit: Maximum number of entries to return.
        :type page_limit: int, optional
        :param filter_search: Search on the entry value. A trailing ``*`` matches values starting with the rest; a leading ``*`` matches values ending with the rest; any other value matches values containing it.
        :type filter_search: str, optional
        :param filter_type: Only return entries of this type.
        :type filter_type: MetricAgentFilteringEntryType, optional
        :param sort: Order of the entries, applied after the filters and before pagination: by ``value`` or ``updated_timestamp`` , ascending, or descending with a leading ``-``. An entry without ``updated_timestamp`` sorts as 0. Ties are broken by value ascending (when sorting by ``updated_timestamp`` ), then by entry type. Without ``sort`` , entries keep their stored order: grouped by entry type (metric names, prefixes, except prefixes, except metric names), each in the order the rules store them.
        :type sort: MetricFilteringEntrySort, optional
        :rtype: MetricAgentFilteringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if sort is not unset:
            kwargs["sort"] = sort

        return self._get_agent_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def get_server_filtering_rule(
        self,
        id: str,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_type: Union[MetricServerFilteringEntryType, UnsetType] = unset,
        sort: Union[MetricFilteringEntrySort, UnsetType] = unset,
    ) -> MetricServerFilteringRuleResponse:
        """Get a Server filtering rule.

        Get one Server filtering rule: a page of its entries, with the rule in meta.

        :param id: Filtering rule ID.
        :type id: str
        :param page_offset: Offset of the first entry to return.
        :type page_offset: int, optional
        :param page_limit: Maximum number of entries to return.
        :type page_limit: int, optional
        :param filter_search: Search on the entry value. A trailing ``*`` matches values starting with the rest; a leading ``*`` matches values ending with the rest; any other value matches values containing it.
        :type filter_search: str, optional
        :param filter_type: Only return entries of this type.
        :type filter_type: MetricServerFilteringEntryType, optional
        :param sort: Order of the entries, applied after the filters and before pagination: by ``value`` or ``updated_timestamp`` , ascending, or descending with a leading ``-``. An entry without ``updated_timestamp`` sorts as 0. Ties are broken by value ascending (when sorting by ``updated_timestamp`` ), then by entry type. Without ``sort`` , entries keep their stored order: grouped by entry type (metric names, prefixes, except prefixes, except metric names), each in the order the rules store them.
        :type sort: MetricFilteringEntrySort, optional
        :rtype: MetricServerFilteringRuleResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if sort is not unset:
            kwargs["sort"] = sort

        return self._get_server_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def list_agent_filtering_entries(
        self,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_type: Union[MetricAgentFilteringEntryType, UnsetType] = unset,
        sort: Union[MetricFilteringEntrySort, UnsetType] = unset,
    ) -> MetricAgentFilteringEntryListResponse:
        """List Agent filtering entries.

        List the entries of every Agent rule, with the rules attached to each.

        :param page_offset: Offset of the first entry to return.
        :type page_offset: int, optional
        :param page_limit: Maximum number of entries to return.
        :type page_limit: int, optional
        :param filter_search: Search on the entry value. A trailing ``*`` matches values starting with the rest; a leading ``*`` matches values ending with the rest; any other value matches values containing it.
        :type filter_search: str, optional
        :param filter_type: Only return entries of this type.
        :type filter_type: MetricAgentFilteringEntryType, optional
        :param sort: Order of the entries, applied after the filters and before pagination: by ``value`` or ``updated_timestamp`` , ascending, or descending with a leading ``-``. An entry without ``updated_timestamp`` sorts as 0. Ties are broken by value ascending (when sorting by ``updated_timestamp`` ), then by entry type. Without ``sort`` , entries keep their stored order: grouped by entry type (metric names, prefixes, except prefixes, except metric names), each in the order the rules store them.
        :type sort: MetricFilteringEntrySort, optional
        :rtype: MetricAgentFilteringEntryListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_agent_filtering_entries_endpoint.call_with_http_info(**kwargs)

    def list_agent_filtering_rules(
        self,
        *,
        sort: Union[MetricFilteringRuleSort, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> MetricAgentFilteringRuleListResponse:
        """List Agent filtering rules.

        List Agent filtering rule summaries, sorted then paginated.

        :param sort: Sort by ``modified_at`` or ``name``. Prefix with ``-`` for descending order. Defaults to ``-modified_at`` , with the most recently modified rules first. Ties are ordered by name (by most recent ``modified_at`` when sorting by name), then by rule ID and type.
        :type sort: MetricFilteringRuleSort, optional
        :param page_offset: Offset of the first rule to return, in sort order.
        :type page_offset: int, optional
        :param page_limit: Maximum number of rules to return. The default holds every rule of an organization.
        :type page_limit: int, optional
        :rtype: MetricAgentFilteringRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        if sort is not unset:
            kwargs["sort"] = sort

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_agent_filtering_rules_endpoint.call_with_http_info(**kwargs)

    def list_filtering_rules(
        self,
        *,
        sort: Union[MetricFilteringRuleSort, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> MetricFilteringRuleListResponse:
        """List filtering rules.

        List Agent and Server filtering rule summaries together, as one list sorted then paginated as a whole. Agent and Server rules are not grouped by kind.

        :param sort: Sort by ``modified_at`` or ``name``. Prefix with ``-`` for descending order. Defaults to ``-modified_at`` , with the most recently modified rules first. Ties are ordered by name (by most recent ``modified_at`` when sorting by name), then by rule ID and type.
        :type sort: MetricFilteringRuleSort, optional
        :param page_offset: Offset of the first rule to return, in sort order.
        :type page_offset: int, optional
        :param page_limit: Maximum number of rules to return. The default holds every rule of an organization.
        :type page_limit: int, optional
        :rtype: MetricFilteringRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        if sort is not unset:
            kwargs["sort"] = sort

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_filtering_rules_endpoint.call_with_http_info(**kwargs)

    def list_server_filtering_entries(
        self,
        *,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
        filter_search: Union[str, UnsetType] = unset,
        filter_type: Union[MetricServerFilteringEntryType, UnsetType] = unset,
        sort: Union[MetricFilteringEntrySort, UnsetType] = unset,
    ) -> MetricServerFilteringEntryListResponse:
        """List Server filtering entries.

        List the entries of every Server rule, with the rules attached to each.

        :param page_offset: Offset of the first entry to return.
        :type page_offset: int, optional
        :param page_limit: Maximum number of entries to return.
        :type page_limit: int, optional
        :param filter_search: Search on the entry value. A trailing ``*`` matches values starting with the rest; a leading ``*`` matches values ending with the rest; any other value matches values containing it.
        :type filter_search: str, optional
        :param filter_type: Only return entries of this type.
        :type filter_type: MetricServerFilteringEntryType, optional
        :param sort: Order of the entries, applied after the filters and before pagination: by ``value`` or ``updated_timestamp`` , ascending, or descending with a leading ``-``. An entry without ``updated_timestamp`` sorts as 0. Ties are broken by value ascending (when sorting by ``updated_timestamp`` ), then by entry type. Without ``sort`` , entries keep their stored order: grouped by entry type (metric names, prefixes, except prefixes, except metric names), each in the order the rules store them.
        :type sort: MetricFilteringEntrySort, optional
        :rtype: MetricServerFilteringEntryListResponse
        """
        kwargs: Dict[str, Any] = {}
        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        if filter_search is not unset:
            kwargs["filter_search"] = filter_search

        if filter_type is not unset:
            kwargs["filter_type"] = filter_type

        if sort is not unset:
            kwargs["sort"] = sort

        return self._list_server_filtering_entries_endpoint.call_with_http_info(**kwargs)

    def list_server_filtering_rules(
        self,
        *,
        sort: Union[MetricFilteringRuleSort, UnsetType] = unset,
        page_offset: Union[int, UnsetType] = unset,
        page_limit: Union[int, UnsetType] = unset,
    ) -> MetricServerFilteringRuleListResponse:
        """List Server filtering rules.

        List Server filtering rule summaries, sorted then paginated.

        :param sort: Sort by ``modified_at`` or ``name``. Prefix with ``-`` for descending order. Defaults to ``-modified_at`` , with the most recently modified rules first. Ties are ordered by name (by most recent ``modified_at`` when sorting by name), then by rule ID and type.
        :type sort: MetricFilteringRuleSort, optional
        :param page_offset: Offset of the first rule to return, in sort order.
        :type page_offset: int, optional
        :param page_limit: Maximum number of rules to return. The default holds every rule of an organization.
        :type page_limit: int, optional
        :rtype: MetricServerFilteringRuleListResponse
        """
        kwargs: Dict[str, Any] = {}
        if sort is not unset:
            kwargs["sort"] = sort

        if page_offset is not unset:
            kwargs["page_offset"] = page_offset

        if page_limit is not unset:
            kwargs["page_limit"] = page_limit

        return self._list_server_filtering_rules_endpoint.call_with_http_info(**kwargs)

    def update_agent_filtering_rule(
        self,
        id: str,
        body: MetricAgentFilteringRuleUpdateRequest,
    ) -> MetricAgentFilteringRuleMutationResponse:
        """Update an Agent filtering rule.

        Rename one Agent filtering rule, add or remove entries. Prefix ( ``metric_agent_filtering_prefixes`` ) and except-prefix ( ``metric_agent_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed on writes. Exact metric name entries ( ``metric_agent_filtering_metric_names`` , ``metric_agent_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :param id: Filtering rule ID.
        :type id: str
        :type body: MetricAgentFilteringRuleUpdateRequest
        :rtype: MetricAgentFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_agent_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def update_agent_filtering_rule_entries(
        self,
        id: str,
        body: MetricAgentFilteringRuleReplaceRequest,
    ) -> MetricAgentFilteringRuleMutationResponse:
        """Replace an Agent filtering rule.

        Replace the whole entry set of one Agent filtering rule. The name is kept when omitted. Prefix ( ``metric_agent_filtering_prefixes`` ) and except-prefix ( ``metric_agent_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed. Exact metric name entries ( ``metric_agent_filtering_metric_names`` , ``metric_agent_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :param id: Filtering rule ID.
        :type id: str
        :type body: MetricAgentFilteringRuleReplaceRequest
        :rtype: MetricAgentFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_agent_filtering_rule_entries_endpoint.call_with_http_info(**kwargs)

    def update_server_filtering_rule(
        self,
        id: str,
        body: MetricServerFilteringRuleUpdateRequest,
    ) -> MetricServerFilteringRuleMutationResponse:
        """Update a Server filtering rule.

        Rename one Server filtering rule, add or remove entries. Prefix ( ``metric_server_filtering_prefixes`` ) and except-prefix ( ``metric_server_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed on writes. Exact metric name entries ( ``metric_server_filtering_metric_names`` , ``metric_server_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :param id: Filtering rule ID.
        :type id: str
        :type body: MetricServerFilteringRuleUpdateRequest
        :rtype: MetricServerFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_server_filtering_rule_endpoint.call_with_http_info(**kwargs)

    def update_server_filtering_rule_entries(
        self,
        id: str,
        body: MetricServerFilteringRuleReplaceRequest,
    ) -> MetricServerFilteringRuleMutationResponse:
        """Replace a Server filtering rule.

        Replace the whole entry set of one Server filtering rule. The name is kept when omitted. Prefix ( ``metric_server_filtering_prefixes`` ) and except-prefix ( ``metric_server_filtering_except_prefixes`` ) entries must be literal metric-name prefixes ending in ``.`` (for example, ``myapp.`` or ``a.b.`` ), starting with a letter and containing only letters, digits, periods, and underscores; wildcard ``*`` (including match-all ``*`` and ``myapp.*`` ) and partial prefixes without a trailing dot (such as ``s`` or ``myapp`` ) are not allowed. Exact metric name entries ( ``metric_server_filtering_metric_names`` , ``metric_server_filtering_except_metric_names`` ) remain exact metric names with no trailing dot required.

        :param id: Filtering rule ID.
        :type id: str
        :type body: MetricServerFilteringRuleReplaceRequest
        :rtype: MetricServerFilteringRuleMutationResponse
        """
        kwargs: Dict[str, Any] = {}
        kwargs["id"] = id

        kwargs["body"] = body

        return self._update_server_filtering_rule_entries_endpoint.call_with_http_info(**kwargs)
