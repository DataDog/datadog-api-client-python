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
    from datadog_api_client.v1_20270101.model.between_mode_query_conversion_type import BetweenModeQueryConversionType
    from datadog_api_client.v1_20270101.model.between_mode_query_counting_method import BetweenModeQueryCountingMethod
    from datadog_api_client.v1_20270101.model.between_mode_query_data_source import BetweenModeQueryDataSource
    from datadog_api_client.v1_20270101.model.between_mode_query_expanded_prefixes_item import (
        BetweenModeQueryExpandedPrefixesItem,
    )
    from datadog_api_client.v1_20270101.model.journey_map_group_by import JourneyMapGroupBy
    from datadog_api_client.v1_20270101.model.between_mode_query_sampling import BetweenModeQuerySampling
    from datadog_api_client.v1_20270101.model.user_journey_search import UserJourneySearch
    from datadog_api_client.v1_20270101.model.between_mode_query_target import BetweenModeQueryTarget


class BetweenModeQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.between_mode_query_conversion_type import (
            BetweenModeQueryConversionType,
        )
        from datadog_api_client.v1_20270101.model.between_mode_query_counting_method import (
            BetweenModeQueryCountingMethod,
        )
        from datadog_api_client.v1_20270101.model.between_mode_query_data_source import BetweenModeQueryDataSource
        from datadog_api_client.v1_20270101.model.between_mode_query_expanded_prefixes_item import (
            BetweenModeQueryExpandedPrefixesItem,
        )
        from datadog_api_client.v1_20270101.model.journey_map_group_by import JourneyMapGroupBy
        from datadog_api_client.v1_20270101.model.between_mode_query_sampling import BetweenModeQuerySampling
        from datadog_api_client.v1_20270101.model.user_journey_search import UserJourneySearch
        from datadog_api_client.v1_20270101.model.between_mode_query_target import BetweenModeQueryTarget

        return {
            "conversion_type": (BetweenModeQueryConversionType,),
            "counting_method": (BetweenModeQueryCountingMethod,),
            "data_source": (BetweenModeQueryDataSource,),
            "entries_per_step": (float,),
            "event_filter": (str,),
            "expanded_prefixes": ([BetweenModeQueryExpandedPrefixesItem],),
            "group_by": ([JourneyMapGroupBy],),
            "sampling": (BetweenModeQuerySampling,),
            "search": (UserJourneySearch,),
            "target": (BetweenModeQueryTarget,),
        }

    attribute_map = {
        "conversion_type": "conversion_type",
        "counting_method": "counting_method",
        "data_source": "data_source",
        "entries_per_step": "entries_per_step",
        "event_filter": "event_filter",
        "expanded_prefixes": "expanded_prefixes",
        "group_by": "group_by",
        "sampling": "sampling",
        "search": "search",
        "target": "target",
    }

    def __init__(
        self_,
        data_source: BetweenModeQueryDataSource,
        search: UserJourneySearch,
        target: BetweenModeQueryTarget,
        conversion_type: Union[BetweenModeQueryConversionType, UnsetType] = unset,
        counting_method: Union[BetweenModeQueryCountingMethod, UnsetType] = unset,
        entries_per_step: Union[float, UnsetType] = unset,
        event_filter: Union[str, UnsetType] = unset,
        expanded_prefixes: Union[List[BetweenModeQueryExpandedPrefixesItem], UnsetType] = unset,
        group_by: Union[List[JourneyMapGroupBy], UnsetType] = unset,
        sampling: Union[BetweenModeQuerySampling, UnsetType] = unset,
        **kwargs,
    ):
        """
        Journey Map query visualizing paths between two funnel steps.

        :param conversion_type: Between Mode Query Conversion Type.
        :type conversion_type: BetweenModeQueryConversionType, optional

        :param counting_method: Between Mode Query Counting Method.
        :type counting_method: BetweenModeQueryCountingMethod, optional

        :param data_source: Data source for the query.
        :type data_source: BetweenModeQueryDataSource

        :param entries_per_step: Max nodes shown per step
        :type entries_per_step: float, optional

        :param event_filter: Filters intermediate events by type
        :type event_filter: str, optional

        :param expanded_prefixes: Expanded prefixes.
        :type expanded_prefixes: [BetweenModeQueryExpandedPrefixesItem], optional

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [JourneyMapGroupBy], optional

        :param sampling: Between Mode Query Sampling.
        :type sampling: BetweenModeQuerySampling, optional

        :param search: User Journey Search.
        :type search: UserJourneySearch

        :param target: Between Mode Query Target.
        :type target: BetweenModeQueryTarget
        """
        if conversion_type is not unset:
            kwargs["conversion_type"] = conversion_type
        if counting_method is not unset:
            kwargs["counting_method"] = counting_method
        if entries_per_step is not unset:
            kwargs["entries_per_step"] = entries_per_step
        if event_filter is not unset:
            kwargs["event_filter"] = event_filter
        if expanded_prefixes is not unset:
            kwargs["expanded_prefixes"] = expanded_prefixes
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if sampling is not unset:
            kwargs["sampling"] = sampling
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.search = search
        self_.target = target
