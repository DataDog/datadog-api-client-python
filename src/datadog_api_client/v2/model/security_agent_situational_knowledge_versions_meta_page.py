# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentSituationalKnowledgeVersionsMetaPage(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "total_filtered_count": (int,),
        }

    attribute_map = {
        "total_filtered_count": "total_filtered_count",
    }

    def __init__(self_, total_filtered_count: int, **kwargs):
        """
        Pagination metadata for situational knowledge versions.

        :param total_filtered_count: Total number of versions for this entry across all pages.
        :type total_filtered_count: int
        """
        super().__init__(kwargs)

        self_.total_filtered_count = total_filtered_count
