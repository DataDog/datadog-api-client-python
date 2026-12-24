# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ActionPlatformSavedActionPage(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "total_count": (int,),
            "total_filtered_count": (int,),
        }

    attribute_map = {
        "total_count": "totalCount",
        "total_filtered_count": "totalFilteredCount",
    }

    def __init__(self_, total_count: int, total_filtered_count: int, **kwargs):
        """
        Saved action page counts. Property names use camel case.

        :param total_count: Total number of saved actions.
        :type total_count: int

        :param total_filtered_count: Filtered number of saved actions.
        :type total_filtered_count: int
        """
        super().__init__(kwargs)

        self_.total_count = total_count
        self_.total_filtered_count = total_filtered_count
