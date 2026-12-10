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
    from datadog_api_client.v2.model.gpu_benchmark_dataset import GpuBenchmarkDataset


class GpuBenchmarkDatasetResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset import GpuBenchmarkDataset

        return {
            "data": (GpuBenchmarkDataset,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GpuBenchmarkDataset, **kwargs):
        """
        Response with a benchmark dataset.

        :param data: A benchmark dataset, to replay the organization's own traffic: uploaded to Datadog, or left in a customer cluster, on a volume its runs mount.
        :type data: GpuBenchmarkDataset
        """
        super().__init__(kwargs)

        self_.data = data
