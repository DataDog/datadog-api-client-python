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
    from datadog_api_client.v2.model.ai_gateway_deletion_review_data import AiGatewayDeletionReviewData


class AiGatewayDeletionReviewResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_deletion_review_data import AiGatewayDeletionReviewData

        return {
            "data": (AiGatewayDeletionReviewData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AiGatewayDeletionReviewData, **kwargs):
        """
        Read-only review for a specific user and selected resource.

        :param data: Review identifier and visible changes.
        :type data: AiGatewayDeletionReviewData
        """
        super().__init__(kwargs)

        self_.data = data
