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
    from datadog_api_client.v1_20270101.model.slo_list_query_display_mode import SloListQueryDisplayMode
    from datadog_api_client.v1_20270101.model.slo_list_query_rollup import SloListQueryRollup
    from datadog_api_client.v1_20270101.model.sort_pair import SortPair


class SloListQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.slo_list_query_display_mode import SloListQueryDisplayMode
        from datadog_api_client.v1_20270101.model.slo_list_query_rollup import SloListQueryRollup
        from datadog_api_client.v1_20270101.model.sort_pair import SortPair

        return {
            "display_mode": (SloListQueryDisplayMode,),
            "limit": (float,),
            "query_string": (str,),
            "rollup": (SloListQueryRollup,),
            "sort": ([SortPair],),
        }

    attribute_map = {
        "display_mode": "display_mode",
        "limit": "limit",
        "query_string": "query_string",
        "rollup": "rollup",
        "sort": "sort",
    }

    def __init__(
        self_,
        query_string: str,
        display_mode: Union[SloListQueryDisplayMode, UnsetType] = unset,
        limit: Union[float, UnsetType] = unset,
        rollup: Union[SloListQueryRollup, UnsetType] = unset,
        sort: Union[List[SortPair], UnsetType] = unset,
        **kwargs,
    ):
        """
        Slo List Query.

        :param display_mode: Slo List Query Display Mode.
        :type display_mode: SloListQueryDisplayMode, optional

        :param limit: Limit.
        :type limit: float, optional

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param rollup: Slo List Query Rollup.
        :type rollup: SloListQueryRollup, optional

        :param sort: Sorting configuration for the results.
        :type sort: [SortPair], optional
        """
        if display_mode is not unset:
            kwargs["display_mode"] = display_mode
        if limit is not unset:
            kwargs["limit"] = limit
        if rollup is not unset:
            kwargs["rollup"] = rollup
        if sort is not unset:
            kwargs["sort"] = sort
        super().__init__(kwargs)

        self_.query_string = query_string
