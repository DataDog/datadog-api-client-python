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
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute import UserJourneyFunnelQueryCompute
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query_data_source import (
        UserJourneyFunnelQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.user_journey_group_by import UserJourneyGroupBy
    from datadog_api_client.v1_20270101.model.user_journey_funnel_query_sampling import UserJourneyFunnelQuerySampling
    from datadog_api_client.v1_20270101.model.formula_user_journey_query_search import FormulaUserJourneyQuerySearch
    from datadog_api_client.v1_20270101.model.graph_query_search import GraphQuerySearch
    from datadog_api_client.v1_20270101.model.user_journey_search import UserJourneySearch


class UserJourneyFunnelQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query_compute import UserJourneyFunnelQueryCompute
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query_data_source import (
            UserJourneyFunnelQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.user_journey_group_by import UserJourneyGroupBy
        from datadog_api_client.v1_20270101.model.user_journey_funnel_query_sampling import (
            UserJourneyFunnelQuerySampling,
        )
        from datadog_api_client.v1_20270101.model.formula_user_journey_query_search import FormulaUserJourneyQuerySearch

        return {
            "compute": (UserJourneyFunnelQueryCompute,),
            "data_source": (UserJourneyFunnelQueryDataSource,),
            "exclude_anonymous_traffic": (bool,),
            "group_by": ([UserJourneyGroupBy],),
            "sampling": (UserJourneyFunnelQuerySampling,),
            "search": (FormulaUserJourneyQuerySearch,),
        }

    attribute_map = {
        "compute": "compute",
        "data_source": "data_source",
        "exclude_anonymous_traffic": "exclude_anonymous_traffic",
        "group_by": "group_by",
        "sampling": "sampling",
        "search": "search",
    }

    def __init__(
        self_,
        compute: UserJourneyFunnelQueryCompute,
        data_source: UserJourneyFunnelQueryDataSource,
        search: Union[FormulaUserJourneyQuerySearch, GraphQuerySearch, UserJourneySearch],
        exclude_anonymous_traffic: Union[bool, UnsetType] = unset,
        group_by: Union[List[UserJourneyGroupBy], UnsetType] = unset,
        sampling: Union[UserJourneyFunnelQuerySampling, UnsetType] = unset,
        **kwargs,
    ):
        """
        User Journey Funnel Query.

        :param compute: Aggregation computation configuration.
        :type compute: UserJourneyFunnelQueryCompute

        :param data_source: Data source for the query.
        :type data_source: UserJourneyFunnelQueryDataSource

        :param exclude_anonymous_traffic: Whether to exclude anonymous traffic.
        :type exclude_anonymous_traffic: bool, optional

        :param group_by: Grouping rules for aggregating results.
        :type group_by: [UserJourneyGroupBy], optional

        :param sampling: User Journey Funnel Query Sampling.
        :type sampling: UserJourneyFunnelQuerySampling, optional

        :param search: Formula User Journey Query Search.
        :type search: FormulaUserJourneyQuerySearch
        """
        if exclude_anonymous_traffic is not unset:
            kwargs["exclude_anonymous_traffic"] = exclude_anonymous_traffic
        if group_by is not unset:
            kwargs["group_by"] = group_by
        if sampling is not unset:
            kwargs["sampling"] = sampling
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.search = search
