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
    from datadog_api_client.v2.model.gpu_benchmark_dataset_format import GpuBenchmarkDatasetFormat
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_dataset_volume import GpuBenchmarkDatasetVolume


class GpuBenchmarkDatasetCreateAttributes(ModelNormal):
    validations = {
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_format import GpuBenchmarkDatasetFormat
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_dataset_volume import GpuBenchmarkDatasetVolume

        return {
            "format": (GpuBenchmarkDatasetFormat,),
            "has_timestamps": (bool,),
            "location": (GpuBenchmarkLocation,),
            "name": (str,),
            "volume": (GpuBenchmarkDatasetVolume,),
        }

    attribute_map = {
        "format": "format",
        "has_timestamps": "has_timestamps",
        "location": "location",
        "name": "name",
        "volume": "volume",
    }

    def __init__(
        self_,
        format: GpuBenchmarkDatasetFormat,
        name: str,
        has_timestamps: Union[bool, UnsetType] = unset,
        location: Union[GpuBenchmarkLocation, UnsetType] = unset,
        volume: Union[GpuBenchmarkDatasetVolume, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes to create a benchmark dataset with.

        :param format: The format of the records of a benchmark dataset.
        :type format: GpuBenchmarkDatasetFormat

        :param has_timestamps: For a ``mooncake_trace`` dataset in a cluster, declares that every record has a timestamp, for ``timestamps`` replay. Weka traces always have them. Not allowed for an uploaded dataset, whose value is computed from its records.
        :type has_timestamps: bool, optional

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation, optional

        :param name: The name of the dataset, from 1 to 200 characters.
        :type name: str

        :param volume: Where a dataset is in its cluster: a file (Mooncake traces) or a directory of
            per-trace JSON files (Weka traces) on a PersistentVolumeClaim of the cluster's
            benchmark namespace, ``datadog-gpu-benchmark``. Runs mount it read-only; Datadog never
            reads it, so its records are only checked when a run loads them. Required for a
            dataset in a cluster, and not allowed otherwise.
        :type volume: GpuBenchmarkDatasetVolume, optional
        """
        if has_timestamps is not unset:
            kwargs["has_timestamps"] = has_timestamps
        if location is not unset:
            kwargs["location"] = location
        if volume is not unset:
            kwargs["volume"] = volume
        super().__init__(kwargs)

        self_.format = format
        self_.name = name
