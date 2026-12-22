# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AiGatewayDeletionReviewType(ModelSimple):
    """
    Identifies a deletion review.

    :param value: If omitted defaults to "deletion-reviews". Must be one of ["deletion-reviews"].
    :type value: str
    """

    allowed_values = {
        "deletion-reviews",
    }
    DELETION_REVIEWS: ClassVar["AiGatewayDeletionReviewType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AiGatewayDeletionReviewType.DELETION_REVIEWS = AiGatewayDeletionReviewType("deletion-reviews")
