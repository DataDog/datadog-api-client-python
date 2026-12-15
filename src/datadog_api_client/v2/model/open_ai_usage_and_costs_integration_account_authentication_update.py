# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class OpenAIUsageAndCostsIntegrationAccountAuthenticationUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        Authentication for updating the OpenAI Usage and Costs integration account. Set exactly one method.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAIUsageAndCostsIntegrationAccountBearerTokenAuthType

        :param token: An admin-scoped OpenAI API key. Create it on the [Admin keys page](https://platform.openai.com/settings/organization/admin-keys) of your OpenAI organization settings. Project-scoped and standard keys cannot read organization usage or costs. Admin keys cannot call model endpoints; to run evaluations in LLM Observability, use the OpenAI Model Inference integration.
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
        from datadog_api_client.v2.model.open_ai_usage_and_costs_integration_account_bearer_token_auth_update import (
            OpenAIUsageAndCostsIntegrationAccountBearerTokenAuthUpdate,
        )

        return {
            "oneOf": [
                OpenAIUsageAndCostsIntegrationAccountBearerTokenAuthUpdate,
            ],
        }
