# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.gpu_benchmark_dataset_format import GpuBenchmarkDatasetFormat
    from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
    from datadog_api_client.v2.model.gpu_benchmark_dataset_status import GpuBenchmarkDatasetStatus
    from datadog_api_client.v2.model.gpu_benchmark_dataset_volume import GpuBenchmarkDatasetVolume


class GpuBenchmarkDatasetAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_format import GpuBenchmarkDatasetFormat
        from datadog_api_client.v2.model.gpu_benchmark_location import GpuBenchmarkLocation
        from datadog_api_client.v2.model.gpu_benchmark_dataset_status import GpuBenchmarkDatasetStatus
        from datadog_api_client.v2.model.gpu_benchmark_dataset_volume import GpuBenchmarkDatasetVolume

        return {
            "completed_at": (datetime,),
            "created_at": (datetime,),
            "created_by": (str,),
            "format": (GpuBenchmarkDatasetFormat,),
            "has_timestamps": (bool,),
            "location": (GpuBenchmarkLocation,),
            "name": (str,),
            "part_count": (int,),
            "record_count": (int,),
            "size_bytes": (int,),
            "status": (GpuBenchmarkDatasetStatus,),
            "updated_at": (datetime,),
            "volume": (GpuBenchmarkDatasetVolume,),
        }

    attribute_map = {
        "completed_at": "completed_at",
        "created_at": "created_at",
        "created_by": "created_by",
        "format": "format",
        "has_timestamps": "has_timestamps",
        "location": "location",
        "name": "name",
        "part_count": "part_count",
        "record_count": "record_count",
        "size_bytes": "size_bytes",
        "status": "status",
        "updated_at": "updated_at",
        "volume": "volume",
    }

    def __init__(
        self_,
        created_at: datetime,
        created_by: str,
        format: GpuBenchmarkDatasetFormat,
        has_timestamps: bool,
        name: str,
        record_count: int,
        size_bytes: int,
        status: GpuBenchmarkDatasetStatus,
        updated_at: datetime,
        completed_at: Union[datetime, UnsetType] = unset,
        location: Union[GpuBenchmarkLocation, UnsetType] = unset,
        part_count: Union[int, UnsetType] = unset,
        volume: Union[GpuBenchmarkDatasetVolume, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a benchmark dataset. Its content is never returned.

        :param completed_at: When the upload of the dataset completed. Set once the dataset is ready.
        :type completed_at: datetime, optional

        :param created_at: When the dataset was created.
        :type created_at: datetime

        :param created_by: The UUID of the user who created the dataset.
        :type created_by: str

        :param format: The format of the records of a benchmark dataset.
        :type format: GpuBenchmarkDatasetFormat

        :param has_timestamps: Whether the records of the dataset have timestamps, which ``timestamps`` replay needs. Computed from the records of an uploaded dataset; declared for a dataset in a cluster, and always true for Weka traces.
        :type has_timestamps: bool

        :param location: Where runs execute. Part of the run definition.
        :type location: GpuBenchmarkLocation, optional

        :param name: The name of the dataset.
        :type name: str

        :param part_count: The number of parts of the dataset. Set once an uploaded dataset is ready. Not set for a dataset in a cluster.
        :type part_count: int, optional

        :param record_count: The number of records of the dataset. Set once an uploaded dataset is ready. 0 for a dataset in a cluster, which Datadog never reads.
        :type record_count: int

        :param size_bytes: The size of the dataset in bytes. Set once an uploaded dataset is ready. 0 for a dataset in a cluster, which Datadog never reads.
        :type size_bytes: int

        :param status: The status of a benchmark dataset, ``uploading`` until its upload completes, then ``ready``. A dataset in a cluster has nothing to upload, and is ``ready`` once created.
        :type status: GpuBenchmarkDatasetStatus

        :param updated_at: When the dataset was last updated.
        :type updated_at: datetime

        :param volume: Where a dataset is in its cluster: a file (Mooncake traces) or a directory of
            per-trace JSON files (Weka traces) on a PersistentVolumeClaim of the cluster's
            benchmark namespace, ``datadog-gpu-benchmark``. Runs mount it read-only; Datadog never
            reads it, so its records are only checked when a run loads them. Required for a
            dataset in a cluster, and not allowed otherwise.
        :type volume: GpuBenchmarkDatasetVolume, optional
        """
        if completed_at is not unset:
            kwargs["completed_at"] = completed_at
        if location is not unset:
            kwargs["location"] = location
        if part_count is not unset:
            kwargs["part_count"] = part_count
        if volume is not unset:
            kwargs["volume"] = volume
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.created_by = created_by
        self_.format = format
        self_.has_timestamps = has_timestamps
        self_.name = name
        self_.record_count = record_count
        self_.size_bytes = size_bytes
        self_.status = status
        self_.updated_at = updated_at
