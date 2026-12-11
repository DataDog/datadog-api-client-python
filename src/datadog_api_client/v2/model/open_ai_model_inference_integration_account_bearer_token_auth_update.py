# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.open_ai_model_inference_integration_account_bearer_token_auth_type import (
        OpenAIModelInferenceIntegrationAccountBearerTokenAuthType,
    )


class OpenAIModelInferenceIntegrationAccountBearerTokenAuthUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_model_inference_integration_account_bearer_token_auth_type import (
            OpenAIModelInferenceIntegrationAccountBearerTokenAuthType,
        )

        return {
            "auth_type": (OpenAIModelInferenceIntegrationAccountBearerTokenAuthType,),
            "token": (str,),
        }

    attribute_map = {
        "auth_type": "auth_type",
        "token": "token",
    }

    def __init__(
        self_,
        auth_type: OpenAIModelInferenceIntegrationAccountBearerTokenAuthType,
        token: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Bearer token authentication. Use a standard or project-scoped OpenAI API key with Write permission for model capabilities. While ``openai-llm-completions`` is enabled, the API returns a ``422`` response for a key that cannot call the OpenAI chat completions endpoint. Only the provided fields are changed. To keep the stored token, omit ``token``.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAIModelInferenceIntegrationAccountBearerTokenAuthType

        :param token: A standard or project-scoped OpenAI API key with Write permission for model capabilities, so it can call the OpenAI chat completions endpoint. Create it under **API keys** in the `OpenAI platform <https://platform.openai.com/>`_. Admin keys cannot call model endpoints; to collect organization usage and cost data, use the OpenAI Usage and Costs integration with an admin key.
        :type token: str, optional
        """
        if token is not unset:
            kwargs["token"] = token
        super().__init__(kwargs)

        self_.auth_type = auth_type
