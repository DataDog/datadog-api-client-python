# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_dataset import GpuBenchmarkDataset
    from datadog_api_client.v2.model.gpu_benchmark_datasets_response_meta import GpuBenchmarkDatasetsResponseMeta


class GpuBenchmarkDatasetsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset import GpuBenchmarkDataset
        from datadog_api_client.v2.model.gpu_benchmark_datasets_response_meta import GpuBenchmarkDatasetsResponseMeta

        return {
            "data": ([GpuBenchmarkDataset],),
            "meta": (GpuBenchmarkDatasetsResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(self_, data: List[GpuBenchmarkDataset], meta: GpuBenchmarkDatasetsResponseMeta, **kwargs):
        """
        Response with a list of benchmark datasets.

        :param data: A list of benchmark datasets.
        :type data: [GpuBenchmarkDataset]

        :param meta: Metadata of a list of benchmark datasets.
        :type meta: GpuBenchmarkDatasetsResponseMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
