# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.csm_threats_agent_events_query_filter import CSMThreatsAgentEventsQueryFilter
    from datadog_api_client.v2.model.csm_threats_agent_events_query_options import CSMThreatsAgentEventsQueryOptions
    from datadog_api_client.v2.model.csm_threats_agent_events_query_page_options import (
        CSMThreatsAgentEventsQueryPageOptions,
    )
    from datadog_api_client.v2.model.csm_threats_agent_events_sort import CSMThreatsAgentEventsSort


class CSMThreatsAgentEventsSearchRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.csm_threats_agent_events_query_filter import CSMThreatsAgentEventsQueryFilter
        from datadog_api_client.v2.model.csm_threats_agent_events_query_options import CSMThreatsAgentEventsQueryOptions
        from datadog_api_client.v2.model.csm_threats_agent_events_query_page_options import (
            CSMThreatsAgentEventsQueryPageOptions,
        )
        from datadog_api_client.v2.model.csm_threats_agent_events_sort import CSMThreatsAgentEventsSort

        return {
            "filter": (CSMThreatsAgentEventsQueryFilter,),
            "options": (CSMThreatsAgentEventsQueryOptions,),
            "page": (CSMThreatsAgentEventsQueryPageOptions,),
            "sort": (CSMThreatsAgentEventsSort,),
        }

    attribute_map = {
        "filter": "filter",
        "options": "options",
        "page": "page",
        "sort": "sort",
    }

    def __init__(
        self_,
        filter: Union[CSMThreatsAgentEventsQueryFilter, UnsetType] = unset,
        options: Union[CSMThreatsAgentEventsQueryOptions, UnsetType] = unset,
        page: Union[CSMThreatsAgentEventsQueryPageOptions, UnsetType] = unset,
        sort: Union[CSMThreatsAgentEventsSort, UnsetType] = unset,
        **kwargs,
    ):
        """
        The request to search Workload Protection agent events.

        :param filter: Search and filter query settings.
        :type filter: CSMThreatsAgentEventsQueryFilter, optional

        :param options: Global query options that are used during the query.
        :type options: CSMThreatsAgentEventsQueryOptions, optional

        :param page: Paging attributes for listing agent events.
        :type page: CSMThreatsAgentEventsQueryPageOptions, optional

        :param sort: Sort order of the agent events.
        :type sort: CSMThreatsAgentEventsSort, optional
        """
        if filter is not unset:
            kwargs["filter"] = filter
        if options is not unset:
            kwargs["options"] = options
        if page is not unset:
            kwargs["page"] = page
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)
