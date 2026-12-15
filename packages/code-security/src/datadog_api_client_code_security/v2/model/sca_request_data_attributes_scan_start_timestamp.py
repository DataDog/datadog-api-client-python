# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ScaRequestDataAttributesScanStartTimestamp(ModelNormal):
    validations = {
        "nanos": {
            "inclusive_maximum": 999999999,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def additional_properties_type(_):
        return None

    _nullable = True

    @cached_property
    def openapi_types(_):
        return {
            "nanos": (int,),
            "seconds": (int,),
        }

    attribute_map = {
        "nanos": "nanos",
        "seconds": "seconds",
    }

    def __init__(self_, nanos: Union[int, UnsetType] = unset, seconds: Union[int, UnsetType] = unset, **kwargs):
        """
        The time when the SCA scan started.

        :param nanos: Non-negative fractions of a second at nanosecond resolution.
        :type nanos: int, optional

        :param seconds: Seconds of UTC time since Unix epoch.
        :type seconds: int, optional
        """
        if nanos is not unset:
            kwargs["nanos"] = nanos
        if seconds is not unset:
            kwargs["seconds"] = seconds
        super().__init__(kwargs)
