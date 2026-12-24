# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.network_sankey_query_compute import NetworkSankeyQueryCompute
    from datadog_api_client.v1_20270101.model.network_sankey_query_data_source import NetworkSankeyQueryDataSource
    from datadog_api_client.v1_20270101.model.network_sankey_query_mode import NetworkSankeyQueryMode
    from datadog_api_client.v1_20270101.model.network_sankey_query_sort import NetworkSankeyQuerySort


class NetworkSankeyQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.network_sankey_query_compute import NetworkSankeyQueryCompute
        from datadog_api_client.v1_20270101.model.network_sankey_query_data_source import NetworkSankeyQueryDataSource
        from datadog_api_client.v1_20270101.model.network_sankey_query_mode import NetworkSankeyQueryMode
        from datadog_api_client.v1_20270101.model.network_sankey_query_sort import NetworkSankeyQuerySort

        return {
            "compute": (NetworkSankeyQueryCompute,),
            "data_source": (NetworkSankeyQueryDataSource,),
            "group_by": ([str],),
            "limit": (float,),
            "mode": (NetworkSankeyQueryMode,),
            "query_string": (str,),
            "should_exclude_missing": (bool,),
            "sort": (NetworkSankeyQuerySort,),
        }

    attribute_map = {
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "limit": "limit",
        "mode": "mode",
        "query_string": "query_string",
        "should_exclude_missing": "should_exclude_missing",
        "sort": "sort",
    }

    def __init__(
        self_,
        data_source: NetworkSankeyQueryDataSource,
        group_by: List[str],
        limit: float,
        mode: NetworkSankeyQueryMode,
        query_string: str,
        compute: Union[NetworkSankeyQueryCompute, UnsetType] = unset,
        should_exclude_missing: Union[bool, UnsetType] = unset,
        sort: Union[NetworkSankeyQuerySort, UnsetType] = unset,
        **kwargs,
    ):
        """
        Network Sankey Query.

        :param compute: Aggregation computation configuration.
        :type compute: NetworkSankeyQueryCompute, optional

        :param data_source: Network data sources, used in NDM and CNM products respectively
        :type data_source: NetworkSankeyQueryDataSource

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [str]

        :param limit: Limit.
        :type limit: float

        :param mode: Display or operating mode.
        :type mode: NetworkSankeyQueryMode

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param should_exclude_missing: Should exclude missing.
        :type should_exclude_missing: bool, optional

        :param sort: Sorting configuration for the results.
        :type sort: NetworkSankeyQuerySort, optional
        """
        if compute is not unset:
            kwargs["compute"] = compute
        if should_exclude_missing is not unset:
            kwargs["should_exclude_missing"] = should_exclude_missing
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.group_by = group_by
        self_.limit = limit
        self_.mode = mode
        self_.query_string = query_string
