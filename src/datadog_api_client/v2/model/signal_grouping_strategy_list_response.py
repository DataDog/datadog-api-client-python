# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_strategy_data import SignalGroupingStrategyData
    from datadog_api_client.v2.model.signal_grouping_strategy_list_links import SignalGroupingStrategyListLinks
    from datadog_api_client.v2.model.signal_grouping_strategy_list_meta import SignalGroupingStrategyListMeta


class SignalGroupingStrategyListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_data import SignalGroupingStrategyData
        from datadog_api_client.v2.model.signal_grouping_strategy_list_links import SignalGroupingStrategyListLinks
        from datadog_api_client.v2.model.signal_grouping_strategy_list_meta import SignalGroupingStrategyListMeta

        return {
            "data": ([SignalGroupingStrategyData],),
            "links": (SignalGroupingStrategyListLinks,),
            "meta": (SignalGroupingStrategyListMeta,),
        }

    attribute_map = {
        "data": "data",
        "links": "links",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: List[SignalGroupingStrategyData],
        links: SignalGroupingStrategyListLinks,
        meta: SignalGroupingStrategyListMeta,
        **kwargs,
    ):
        """
        A paginated list of signal grouping strategies.

        :param data:
        :type data: [SignalGroupingStrategyData]

        :param links: Pagination links for a strategy list.
        :type links: SignalGroupingStrategyListLinks

        :param meta: Pagination metadata for a strategy list.
        :type meta: SignalGroupingStrategyListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.links = links
        self_.meta = meta
