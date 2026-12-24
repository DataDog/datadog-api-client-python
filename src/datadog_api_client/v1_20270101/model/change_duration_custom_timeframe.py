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
    from datadog_api_client.v1_20270101.model.fixed_span2 import FixedSpan2
    from datadog_api_client.v1_20270101.model.change_duration_custom_timeframe_type import (
        ChangeDurationCustomTimeframeType,
    )


class ChangeDurationCustomTimeframe(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.fixed_span2 import FixedSpan2
        from datadog_api_client.v1_20270101.model.change_duration_custom_timeframe_type import (
            ChangeDurationCustomTimeframeType,
        )

        return {
            "custom_timeframe": (FixedSpan2,),
            "type": (ChangeDurationCustomTimeframeType,),
        }

    attribute_map = {
        "custom_timeframe": "custom_timeframe",
        "type": "type",
    }

    def __init__(self_, custom_timeframe: FixedSpan2, type: ChangeDurationCustomTimeframeType, **kwargs):
        """
        Change Duration Custom Timeframe.

        :param custom_timeframe: Fixed Span2.
        :type custom_timeframe: FixedSpan2

        :param type: Type discriminator.
        :type type: ChangeDurationCustomTimeframeType
        """
        super().__init__(kwargs)

        self_.custom_timeframe = custom_timeframe
        self_.type = type
