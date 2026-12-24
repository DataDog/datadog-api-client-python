# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_integration_count import ActionPlatformIntegrationCount


class ActionPlatformConnectionsMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_integration_count import ActionPlatformIntegrationCount

        return {
            "integration_counts": ([ActionPlatformIntegrationCount], none_type),
            "total": (int,),
            "total_filtered": (int,),
        }

    attribute_map = {
        "integration_counts": "integration_counts",
        "total": "total",
        "total_filtered": "total_filtered",
    }

    def __init__(
        self_,
        integration_counts: Union[List[ActionPlatformIntegrationCount], none_type],
        total: int,
        total_filtered: int,
        **kwargs,
    ):
        """
        Connection list metadata. Counts are returned directly in metadata, without a page wrapper.

        :param integration_counts: Counts by integration.
        :type integration_counts: [ActionPlatformIntegrationCount], none_type

        :param total: Total number of connections.
        :type total: int

        :param total_filtered: Number of filtered connections.
        :type total_filtered: int
        """
        super().__init__(kwargs)

        self_.integration_counts = integration_counts
        self_.total = total
        self_.total_filtered = total_filtered
