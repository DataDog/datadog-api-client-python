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
    from datadog_api_client.v2.model.signal_grouping_strategy_configuration_attributes import (
        SignalGroupingStrategyConfigurationAttributes,
    )
    from datadog_api_client.v2.model.signal_grouping_strategies_configuration_type import (
        SignalGroupingStrategiesConfigurationType,
    )


class SignalGroupingStrategyConfigurationData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.signal_grouping_strategy_configuration_attributes import (
            SignalGroupingStrategyConfigurationAttributes,
        )
        from datadog_api_client.v2.model.signal_grouping_strategies_configuration_type import (
            SignalGroupingStrategiesConfigurationType,
        )

        return {
            "attributes": (SignalGroupingStrategyConfigurationAttributes,),
            "id": (str,),
            "type": (SignalGroupingStrategiesConfigurationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SignalGroupingStrategyConfigurationAttributes,
        id: str,
        type: SignalGroupingStrategiesConfigurationType,
        **kwargs,
    ):
        """
        A signal grouping strategy configuration resource.

        :param attributes: The effective strategy configuration and the schema that validates it.
        :type attributes: SignalGroupingStrategyConfigurationAttributes

        :param id: The strategy identifier.
        :type id: str

        :param type: The signal grouping strategy configuration resource type.
        :type type: SignalGroupingStrategiesConfigurationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
