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
    from datadog_api_client.v2.model.signal_grouping_strategy_create_attributes import (
        SignalGroupingStrategyCreateAttributes,
    )
    from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType


class SignalGroupingStrategyCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_create_attributes import (
            SignalGroupingStrategyCreateAttributes,
        )
        from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType

        return {
            "attributes": (SignalGroupingStrategyCreateAttributes,),
            "type": (SignalGroupingStrategiesType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: SignalGroupingStrategyCreateAttributes, type: SignalGroupingStrategiesType, **kwargs
    ):
        """
        A signal grouping strategy create resource.

        :param attributes: The attributes of a user-defined strategy to create. ``definition`` is read-only, and sending it returns a 400 ``invalid_field`` error.
        :type attributes: SignalGroupingStrategyCreateAttributes

        :param type: The signal grouping strategy resource type.
        :type type: SignalGroupingStrategiesType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
