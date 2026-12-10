# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class GpuBenchmarkCostSource(ModelSimple):
    """
    Where the price comes from. `benchmark` is the benchmark's `gpu.hour_price_usd`; `list_price` is an on-demand cloud list price for the GPU model.

    :param value: Must be one of ["benchmark", "list_price"].
    :type value: str
    """

    allowed_values = {
        "benchmark",
        "list_price",
    }
    BENCHMARK: ClassVar["GpuBenchmarkCostSource"]
    LIST_PRICE: ClassVar["GpuBenchmarkCostSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


GpuBenchmarkCostSource.BENCHMARK = GpuBenchmarkCostSource("benchmark")
GpuBenchmarkCostSource.LIST_PRICE = GpuBenchmarkCostSource("list_price")
