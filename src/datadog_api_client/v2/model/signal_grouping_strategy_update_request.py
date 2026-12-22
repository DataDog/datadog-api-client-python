# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.signal_grouping_strategy_update_data import SignalGroupingStrategyUpdateData


class SignalGroupingStrategyUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_update_data import SignalGroupingStrategyUpdateData

        return {
            "data": (SignalGroupingStrategyUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SignalGroupingStrategyUpdateData, **kwargs):
        """
        A request to update a user-defined strategy.

        :param data: A signal grouping strategy update resource.
        :type data: SignalGroupingStrategyUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
