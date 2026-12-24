# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ActionPlatformIntegrationCount(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "filtered_count": (int,),
            "integration_type": (str,),
            "total_count": (int,),
        }

    attribute_map = {
        "filtered_count": "filtered_count",
        "integration_type": "integration_type",
        "total_count": "total_count",
    }

    def __init__(self_, filtered_count: int, integration_type: str, total_count: int, **kwargs):
        """
        Counts for an integration.

        :param filtered_count: Filtered count.
        :type filtered_count: int

        :param integration_type: Integration name.
        :type integration_type: str

        :param total_count: Total count.
        :type total_count: int
        """
        super().__init__(kwargs)

        self_.filtered_count = filtered_count
        self_.integration_type = integration_type
        self_.total_count = total_count
