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
    from datadog_api_client.v2.model.signal_grouping_strategy_update_attributes import (
        SignalGroupingStrategyUpdateAttributes,
    )
    from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType


class SignalGroupingStrategyUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_update_attributes import (
            SignalGroupingStrategyUpdateAttributes,
        )
        from datadog_api_client.v2.model.signal_grouping_strategies_type import SignalGroupingStrategiesType

        return {
            "attributes": (SignalGroupingStrategyUpdateAttributes,),
            "id": (str,),
            "type": (SignalGroupingStrategiesType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: SignalGroupingStrategyUpdateAttributes, id: str, type: SignalGroupingStrategiesType, **kwargs
    ):
        """
        A signal grouping strategy update resource.

        :param attributes: The attributes of a user-defined strategy to update. At least one of ``name`` , ``description`` or ``spec`` is required. ``spec`` replaces the stored spec as a whole. The API rejects explicit ``null`` values for ``strategy_type`` , ``name`` , ``description`` , ``spec`` , ``spec.related`` and ``spec.related.lookback``. ``definition`` is read-only, and sending it returns a 400 ``invalid_field`` error.
        :type attributes: SignalGroupingStrategyUpdateAttributes

        :param id: The strategy identifier. It must match the identifier in the request path.
        :type id: str

        :param type: The signal grouping strategy resource type.
        :type type: SignalGroupingStrategiesType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
