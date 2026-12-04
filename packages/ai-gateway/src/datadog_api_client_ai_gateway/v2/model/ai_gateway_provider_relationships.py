# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_gateway.v2.model.ai_gateway_provider_models_relationship import (
        AiGatewayProviderModelsRelationship,
    )


class AiGatewayProviderRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_gateway.v2.model.ai_gateway_provider_models_relationship import (
            AiGatewayProviderModelsRelationship,
        )

        return {
            "models": (AiGatewayProviderModelsRelationship,),
        }

    attribute_map = {
        "models": "models",
    }

    def __init__(self_, models: AiGatewayProviderModelsRelationship, **kwargs):
        """
        Provider relationships.

        :param models: Model catalog entries associated with a provider.
        :type models: AiGatewayProviderModelsRelationship
        """
        super().__init__(kwargs)

        self_.models = models
