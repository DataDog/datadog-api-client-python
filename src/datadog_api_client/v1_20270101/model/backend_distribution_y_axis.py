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
    from datadog_api_client.v1_20270101.model.backend_distribution_y_axis_max import BackendDistributionYAxisMax
    from datadog_api_client.v1_20270101.model.backend_distribution_y_axis_min import BackendDistributionYAxisMin
    from datadog_api_client.v1_20270101.model.distribution_scale_type import DistributionScaleType


class BackendDistributionYAxis(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.backend_distribution_y_axis_max import BackendDistributionYAxisMax
        from datadog_api_client.v1_20270101.model.backend_distribution_y_axis_min import BackendDistributionYAxisMin
        from datadog_api_client.v1_20270101.model.distribution_scale_type import DistributionScaleType

        return {
            "include_zero": (bool,),
            "label": (str,),
            "max": (BackendDistributionYAxisMax,),
            "min": (BackendDistributionYAxisMin,),
            "scale": (DistributionScaleType,),
            "show_unit": (bool,),
        }

    attribute_map = {
        "include_zero": "include_zero",
        "label": "label",
        "max": "max",
        "min": "min",
        "scale": "scale",
        "show_unit": "show_unit",
    }

    def __init__(
        self_,
        include_zero: Union[bool, UnsetType] = unset,
        label: Union[str, UnsetType] = unset,
        max: Union[BackendDistributionYAxisMax, str, float, UnsetType] = unset,
        min: Union[BackendDistributionYAxisMin, str, float, UnsetType] = unset,
        scale: Union[DistributionScaleType, UnsetType] = unset,
        show_unit: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Backend Distribution YAxis.

        :param include_zero: Include zero on the axis.
        :type include_zero: bool, optional

        :param label: Label.
        :type label: str, optional

        :param max: Specifies maximum numeric value to show on the axis. Defaults to ``auto``.
        :type max: BackendDistributionYAxisMax, optional

        :param min: Specifies minimum numeric value to show on the axis. Defaults to ``auto``.
        :type min: BackendDistributionYAxisMin, optional

        :param scale: Distribution Scale Type.
        :type scale: DistributionScaleType, optional

        :param show_unit: Whether to display the unit.
        :type show_unit: bool, optional
        """
        if include_zero is not unset:
            kwargs["include_zero"] = include_zero
        if label is not unset:
            kwargs["label"] = label
        if max is not unset:
            kwargs["max"] = max
        if min is not unset:
            kwargs["min"] = min
        if scale is not unset:
            kwargs["scale"] = scale
        if show_unit is not unset:
            kwargs["show_unit"] = show_unit
        super().__init__(kwargs)
