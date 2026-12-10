# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_run_data import GpuBenchmarkRunData
    from datadog_api_client.v2.model.gpu_benchmark_list_meta import GpuBenchmarkListMeta


class GpuBenchmarkRunsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_run_data import GpuBenchmarkRunData
        from datadog_api_client.v2.model.gpu_benchmark_list_meta import GpuBenchmarkListMeta

        return {
            "data": ([GpuBenchmarkRunData],),
            "meta": (GpuBenchmarkListMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[GpuBenchmarkRunData], meta: Union[GpuBenchmarkListMeta, UnsetType] = unset, **kwargs
    ):
        """
        A page of GPU benchmark runs.

        :param data: GPU benchmark runs.
        :type data: [GpuBenchmarkRunData]

        :param meta: Metadata of a list.
        :type meta: GpuBenchmarkListMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
