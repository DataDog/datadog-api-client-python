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
    from datadog_api_client.v1_20270101.model.change_directionality import ChangeDirectionality
    from datadog_api_client.v1_20270101.model.change_duration import ChangeDuration
    from datadog_api_client.v1_20270101.model.change_layout import ChangeLayout
    from datadog_api_client.v1_20270101.model.change_type import ChangeType
    from datadog_api_client.v1_20270101.model.change_duration_custom_timeframe import ChangeDurationCustomTimeframe
    from datadog_api_client.v1_20270101.model.change_duration_type import ChangeDurationType


class ComparisonRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.change_directionality import ChangeDirectionality
        from datadog_api_client.v1_20270101.model.change_duration import ChangeDuration
        from datadog_api_client.v1_20270101.model.change_layout import ChangeLayout
        from datadog_api_client.v1_20270101.model.change_type import ChangeType

        return {
            "directionality": (ChangeDirectionality,),
            "duration": (ChangeDuration,),
            "layout": (ChangeLayout,),
            "type": (ChangeType,),
        }

    attribute_map = {
        "directionality": "directionality",
        "duration": "duration",
        "layout": "layout",
        "type": "type",
    }

    def __init__(
        self_,
        duration: Union[ChangeDuration, ChangeDurationCustomTimeframe, ChangeDurationType],
        directionality: Union[ChangeDirectionality, UnsetType] = unset,
        layout: Union[ChangeLayout, UnsetType] = unset,
        type: Union[ChangeType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Comparison Request.

        :param directionality: Change Directionality.
        :type directionality: ChangeDirectionality, optional

        :param duration: Specifies the duration of the comparison period used to retrieve past data.
            This defines how far back in time the comparison should look.

            If the ``type`` is set to ``'custom_timeframe'`` , then the ``custom_timeframe`` field
            must also be provided to define the specific comparison range.
        :type duration: ChangeDuration

        :param layout: Change Layout.
        :type layout: ChangeLayout, optional

        :param type: Change Type.
        :type type: ChangeType, optional
        """
        if directionality is not unset:
            kwargs["directionality"] = directionality
        if layout is not unset:
            kwargs["layout"] = layout
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)

        self_.duration = duration
