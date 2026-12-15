# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_metrics.v2.model.events_compute import EventsCompute
    from datadog_api_client_metrics.v2.model.events_data_source import EventsDataSource
    from datadog_api_client_metrics.v2.model.events_query_group_bys import EventsQueryGroupBys
    from datadog_api_client_metrics.v2.model.events_search import EventsSearch


class EventsTimeseriesQuery(ModelNormal):
    validations = {
        "cross_org_uuids": {
            "max_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_metrics.v2.model.events_compute import EventsCompute
        from datadog_api_client_metrics.v2.model.events_data_source import EventsDataSource
        from datadog_api_client_metrics.v2.model.events_query_group_bys import EventsQueryGroupBys
        from datadog_api_client_metrics.v2.model.events_search import EventsSearch

        return {
            "compute": (EventsCompute,),
            "cross_org_uuids": ([str],),
            "data_source": (EventsDataSource,),
            "group_by": (EventsQueryGroupBys,),
            "indexes": ([str],),
            "name": (str,),
            "search": (EventsSearch,),
        }

    attribute_map = {
        "compute": "compute",
        "cross_org_uuids": "cross_org_uuids",
        "data_source": "data_source",
        "group_by": "group_by",
        "indexes": "indexes",
        "name": "name",
        "search": "search",
    }

    def __init__(
        self_,
        compute: EventsCompute,
        data_source: EventsDataSource,
        cross_org_uuids: Union[List[str], UnsetType] = unset,
        group_by: Union[EventsQueryGroupBys, UnsetType] = unset,
        indexes: Union[List[str], UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        search: Union[EventsSearch, UnsetType] = unset,
        **kwargs,
    ):
        """
        An individual timeseries query for logs, RUM, traces, CI pipelines, security signals, and other event-based data sources. Use this query type for any data source powered by the Events Platform. See the data_source field for the full list of supported sources.

        :param compute: The instructions for what to compute for this query.
        :type compute: EventsCompute

        :param cross_org_uuids: Organization UUIDs to query when using `cross-organization visibility </account_management/org_settings/cross_org_visibility/>`_. Limited to one organization UUID.
        :type cross_org_uuids: [str], optional

        :param data_source: A data source that is powered by the Events Platform.
        :type data_source: EventsDataSource

        :param group_by: The list of facets on which to split results.
        :type group_by: EventsQueryGroupBys, optional

        :param indexes: The indexes in which to search.
        :type indexes: [str], optional

        :param name: The variable name for use in formulas.
        :type name: str, optional

        :param search: Configuration of the search/filter for an events query.
        :type search: EventsSearch, optional
        """
        if cross_org_uuids is not unset:
            kwargs["cross_org_uuids"] = cross_org_uuids
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if indexes is not unset:
            kwargs["indexes"] = indexes
        if name is not unset:
            kwargs["name"] = name
        if search is not unset:
            kwargs["search"] = search
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
