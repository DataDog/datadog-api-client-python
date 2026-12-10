# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class GpuBenchmarkDatasetCompleteAttributes(ModelNormal):
    validations = {
        "part_count": {
            "inclusive_maximum": 16,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "part_count": (int,),
        }

    attribute_map = {
        "part_count": "part_count",
    }

    def __init__(self_, part_count: int, **kwargs):
        """
        Attributes to complete a benchmark dataset upload with.

        :param part_count: The number of parts of the dataset, from 1 to 16.
            Every part from 1 to this number must be uploaded.
        :type part_count: int
        """
        super().__init__(kwargs)

        self_.part_count = part_count
