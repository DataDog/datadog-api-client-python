# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class OpenAICodexIntegrationAccountAuthenticationUpdate(ModelComposed):
    def __init__(self, **kwargs):
        """
        Authentication for updating the OpenAI Codex integration account. Exactly one method is set.

        :param auth_type: The authentication method type.
        :type auth_type: OpenAICodexIntegrationAccountBearerTokenAuthType

        :param token: Workspace-scoped OpenAI Admin key with both the `enterprise.analytics.usage.read` scope (for daily usage metrics) and the `codex.enterprise.analytics.read` scope (for Codex code-review metrics). To collect turn metrics, also grant `chatgpt.enterprise.compliance_logs_platform.workspace_analytics.read` to the same key.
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
        from datadog_api_client.v2.model.open_ai_codex_integration_account_bearer_token_auth_update import (
            OpenAICodexIntegrationAccountBearerTokenAuthUpdate,
        )

        return {
            "oneOf": [
                OpenAICodexIntegrationAccountBearerTokenAuthUpdate,
            ],
        }
