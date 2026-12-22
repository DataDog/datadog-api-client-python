# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.ai_gateway_deletion_effect import AiGatewayDeletionEffect


class AiGatewayDeletionReviewAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.ai_gateway_deletion_effect import AiGatewayDeletionEffect

        return {
            "effects": ([AiGatewayDeletionEffect],),
            "name": (str,),
        }

    attribute_map = {
        "effects": "effects",
        "name": "name",
    }

    def __init__(self_, effects: List[AiGatewayDeletionEffect], name: str, **kwargs):
        """
        Selected resource and effects.

        :param effects: All visible dependent changes.
        :type effects: [AiGatewayDeletionEffect]

        :param name: Name of the selected provider or route.
        :type name: str
        """
        super().__init__(kwargs)

        self_.effects = effects
        self_.name = name
