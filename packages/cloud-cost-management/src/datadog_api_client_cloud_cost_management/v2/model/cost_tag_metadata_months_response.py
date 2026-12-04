# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.cost_tag_metadata_month import CostTagMetadataMonth


class CostTagMetadataMonthsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.cost_tag_metadata_month import CostTagMetadataMonth

        return {
            "data": ([CostTagMetadataMonth],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[CostTagMetadataMonth], **kwargs):
        """
        List of months that have Cloud Cost Management tag metadata for the requested provider, ordered most-recent first and capped at 36 months.

        :param data: List of months that have tag metadata available.
        :type data: [CostTagMetadataMonth]
        """
        super().__init__(kwargs)

        self_.data = data
