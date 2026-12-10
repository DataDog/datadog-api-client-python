# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class GpuBenchmarkDistribution(ModelNormal):
    validations = {
        "stddev": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "mean": (int,),
            "stddev": (int,),
        }

    attribute_map = {
        "mean": "mean",
        "stddev": "stddev",
    }

    def __init__(self_, mean: int, stddev: Union[int, UnsetType] = unset, **kwargs):
        """
        A normal distribution of a count, such as tokens or turns.

        :param mean: Mean of the distribution.
        :type mean: int

        :param stddev: Standard deviation of the distribution.
        :type stddev: int, optional
        """
        if stddev is not unset:
            kwargs["stddev"] = stddev
        super().__init__(kwargs)

        self_.mean = mean
