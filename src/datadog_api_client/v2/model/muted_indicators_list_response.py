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
    from datadog_api_client.v2.model.muted_indicator_data import MutedIndicatorData
    from datadog_api_client.v2.model.muted_indicators_list_meta import MutedIndicatorsListMeta


class MutedIndicatorsListResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.muted_indicator_data import MutedIndicatorData
        from datadog_api_client.v2.model.muted_indicators_list_meta import MutedIndicatorsListMeta

        return {
            "data": ([MutedIndicatorData],),
            "meta": (MutedIndicatorsListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[MutedIndicatorData], meta: MutedIndicatorsListMeta, **kwargs):
        """
        Response for the list muted indicators endpoint.

        :param data: List of muted indicators.
        :type data: [MutedIndicatorData]

        :param meta: Pagination metadata for the muted indicators list.
        :type meta: MutedIndicatorsListMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
