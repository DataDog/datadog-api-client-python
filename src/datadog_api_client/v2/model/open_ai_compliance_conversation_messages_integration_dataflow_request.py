# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class OpenAIComplianceConversationMessagesIntegrationDataflowRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "enabled": (bool,),
        }

    attribute_map = {
        "enabled": "enabled",
    }

    def __init__(self_, enabled: bool, **kwargs):
        """
        User and assistant messages in ChatGPT conversations, including message content, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.conversation_message.read`` scope on the API key. Without it, this dataflow collects no data.

        :param enabled: Whether Datadog collects this data. Defaults to ``false``. Set to ``true`` to start collection.
        :type enabled: bool
        """
        super().__init__(kwargs)

        self_.enabled = enabled
