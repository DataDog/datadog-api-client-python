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
    from datadog_api_client.v2.model.ai_gateway_deletion_review_attributes import AiGatewayDeletionReviewAttributes
    from datadog_api_client.v2.model.ai_gateway_deletion_review_type import AiGatewayDeletionReviewType


class AiGatewayDeletionReviewData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_deletion_review_attributes import AiGatewayDeletionReviewAttributes
        from datadog_api_client.v2.model.ai_gateway_deletion_review_type import AiGatewayDeletionReviewType

        return {
            "attributes": (AiGatewayDeletionReviewAttributes,),
            "id": (str,),
            "type": (AiGatewayDeletionReviewType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: AiGatewayDeletionReviewAttributes, id: str, type: AiGatewayDeletionReviewType, **kwargs
    ):
        """
        Review identifier and visible changes.

        :param attributes: Selected resource and effects.
        :type attributes: AiGatewayDeletionReviewAttributes

        :param id: Opaque review version. Send it when confirming.
        :type id: str

        :param type: Identifies a deletion review.
        :type type: AiGatewayDeletionReviewType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
