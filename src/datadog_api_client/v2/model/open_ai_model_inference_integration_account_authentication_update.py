# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class OpenAIModelInferenceIntegrationAccountAuthenticationUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        Authentication for updating the OpenAI Model Inference integration account. Set exactly one method.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAIModelInferenceIntegrationAccountBearerTokenAuthType

        :param token: A standard or project-scoped OpenAI API key with Write permission for model capabilities, so it can call the OpenAI chat completions endpoint. Create it under **API keys** in the [OpenAI platform](https://platform.openai.com/). Admin keys cannot call model endpoints; to collect organization usage and cost data, use the OpenAI Usage and Costs integration with an admin key.
        :type token: str, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.open_ai_model_inference_integration_account_bearer_token_auth_update import (
            OpenAIModelInferenceIntegrationAccountBearerTokenAuthUpdate,
        )

        return {
            "oneOf": [
                OpenAIModelInferenceIntegrationAccountBearerTokenAuthUpdate,
            ],
        }
