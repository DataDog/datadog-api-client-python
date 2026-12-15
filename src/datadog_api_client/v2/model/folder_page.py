# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class FolderPage(ModelNormal):
    validations = {
        "number": {
            "inclusive_minimum": 1,
        },
        "size": {
            "inclusive_maximum": 100,
            "inclusive_minimum": 1,
        },
        "total_count": {
            "inclusive_minimum": 0,
        },
        "total_filtered_count": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "number": (int,),
            "size": (int,),
            "total_count": (int,),
            "total_filtered_count": (int,),
        }

    attribute_map = {
        "number": "number",
        "size": "size",
        "total_count": "total_count",
        "total_filtered_count": "total_filtered_count",
    }

    def __init__(self_, number: int, size: int, total_count: int, total_filtered_count: int, **kwargs):
        """
        Pagination metadata.

        :param number: The current page number.
        :type number: int

        :param size: The requested page size.
        :type size: int

        :param total_count: The number of notebook folders matching the supplied filters.
        :type total_count: int

        :param total_filtered_count: The total number of notebook folders matching the supplied filters across all pages.
        :type total_filtered_count: int
        """
        super().__init__(kwargs)

        self_.number = number
        self_.size = size
        self_.total_count = total_count
        self_.total_filtered_count = total_filtered_count
