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
    from datadog_api_client.v1_20270101.model.axis_bound import AxisBound
    from datadog_api_client.v1_20270101.model.distribution_scale_type import DistributionScaleType


class DistributionXAxis(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.axis_bound import AxisBound
        from datadog_api_client.v1_20270101.model.distribution_scale_type import DistributionScaleType

        return {
            "include_zero": (bool,),
            "max": (AxisBound,),
            "min": (AxisBound,),
            "num_buckets": (float,),
            "scale": (DistributionScaleType,),
        }

    attribute_map = {
        "include_zero": "include_zero",
        "max": "max",
        "min": "min",
        "num_buckets": "num_buckets",
        "scale": "scale",
    }

    def __init__(
        self_,
        include_zero: Union[bool, UnsetType] = unset,
        max: Union[AxisBound, str, float, UnsetType] = unset,
        min: Union[AxisBound, str, float, UnsetType] = unset,
        num_buckets: Union[float, UnsetType] = unset,
        scale: Union[DistributionScaleType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Axis configuration for the x-axis of a distribution widget
        Since a distribution widget x-axis shows a scale of values, the options are slightly different than normal y-axes

        :param include_zero: Include zero on the axis.
        :type include_zero: bool, optional

        :param max: Axis bound value: a numeric bound, numeric string, or "auto".
        :type max: AxisBound, optional

        :param min: Axis bound value: a numeric bound, numeric string, or "auto".
        :type min: AxisBound, optional

        :param num_buckets: Number of value buckets to target, aka the resolution of the value bins
        :type num_buckets: float, optional

        :param scale: Distribution Scale Type.
        :type scale: DistributionScaleType, optional
        """
        if include_zero is not unset:
            kwargs["include_zero"] = include_zero
        if max is not unset:
            kwargs["max"] = max
        if min is not unset:
            kwargs["min"] = min
        if num_buckets is not unset:
            kwargs["num_buckets"] = num_buckets
        if scale is not unset:
            kwargs["scale"] = scale
        super().__init__(kwargs)
