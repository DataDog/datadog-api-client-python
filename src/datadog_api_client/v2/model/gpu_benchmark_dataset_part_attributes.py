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
    from datadog_api_client.v2.model.gpu_benchmark_dataset_part_encoding import GpuBenchmarkDatasetPartEncoding


class GpuBenchmarkDatasetPartAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.gpu_benchmark_dataset_part_encoding import GpuBenchmarkDatasetPartEncoding

        return {
            "dataset_id": (str,),
            "encoding": (GpuBenchmarkDatasetPartEncoding,),
            "has_timestamps": (bool,),
            "part": (int,),
            "record_count": (int,),
            "size_bytes": (int,),
        }

    attribute_map = {
        "dataset_id": "dataset_id",
        "encoding": "encoding",
        "has_timestamps": "has_timestamps",
        "part": "part",
        "record_count": "record_count",
        "size_bytes": "size_bytes",
    }

    def __init__(
        self_,
        dataset_id: str,
        encoding: GpuBenchmarkDatasetPartEncoding,
        has_timestamps: bool,
        part: int,
        record_count: int,
        size_bytes: int,
        **kwargs,
    ):
        """
        Attributes of an uploaded benchmark dataset part.

        :param dataset_id: The ID of the dataset the part belongs to.
        :type dataset_id: str

        :param encoding: The encoding of an uploaded part, ``gzip`` when the part was sent gzipped, ``identity`` otherwise.
        :type encoding: GpuBenchmarkDatasetPartEncoding

        :param has_timestamps: Whether the records of the part have timestamps.
        :type has_timestamps: bool

        :param part: The part number.
        :type part: int

        :param record_count: The number of records of the part.
        :type record_count: int

        :param size_bytes: The size of the part in bytes.
        :type size_bytes: int
        """
        super().__init__(kwargs)

        self_.dataset_id = dataset_id
        self_.encoding = encoding
        self_.has_timestamps = has_timestamps
        self_.part = part
        self_.record_count = record_count
        self_.size_bytes = size_bytes
