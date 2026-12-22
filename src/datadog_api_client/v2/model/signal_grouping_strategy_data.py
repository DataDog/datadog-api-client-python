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
    from datadog_api_client.v2.model.signal_grouping_strategy_attributes import SignalGroupingStrategyAttributes
    from datadog_api_client.v2.model.signal_grouping_strategy_links import SignalGroupingStrategyLinks
    from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType


class SignalGroupingStrategyData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_attributes import SignalGroupingStrategyAttributes
        from datadog_api_client.v2.model.signal_grouping_strategy_links import SignalGroupingStrategyLinks
        from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType

        return {
            "attributes": (SignalGroupingStrategyAttributes,),
            "id": (str,),
            "links": (SignalGroupingStrategyLinks,),
            "type": (SignalGroupingStrategiesType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "links": "links",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SignalGroupingStrategyAttributes,
        id: str,
        type: SignalGroupingStrategiesType,
        links: Union[SignalGroupingStrategyLinks, UnsetType] = unset,
        **kwargs,
    ):
        """
        A signal grouping strategy resource.

        :param attributes: The attributes of an effective signal grouping strategy.
        :type attributes: SignalGroupingStrategyAttributes

        :param id: The strategy identifier.
        :type id: str

        :param links: Links related to a strategy.
        :type links: SignalGroupingStrategyLinks, optional

        :param type: The signal grouping strategy resource type.
        :type type: SignalGroupingStrategiesType
        """
        if links is not unset:
            kwargs["links"] = links
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
