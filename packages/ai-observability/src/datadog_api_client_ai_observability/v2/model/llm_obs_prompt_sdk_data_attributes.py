# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_chat_template_item import (
        LLMObsPromptChatTemplateItem,
    )
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_config import LLMObsPromptConfig
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_chat_message import LLMObsPromptChatMessage
    from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_message_placeholder import (
        LLMObsPromptMessagePlaceholder,
    )


class LLMObsPromptSDKDataAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_chat_template_item import (
            LLMObsPromptChatTemplateItem,
        )
        from datadog_api_client_ai_observability.v2.model.llm_obs_prompt_config import LLMObsPromptConfig

        return {
            "chat_template": ([LLMObsPromptChatTemplateItem],),
            "config": (LLMObsPromptConfig,),
            "labels": ([str],),
            "prompt_id": (str,),
            "prompt_version_uuid": (str,),
            "template": (str,),
            "version": (str,),
        }

    attribute_map = {
        "chat_template": "chat_template",
        "config": "config",
        "labels": "labels",
        "prompt_id": "prompt_id",
        "prompt_version_uuid": "prompt_version_uuid",
        "template": "template",
        "version": "version",
    }

    def __init__(
        self_,
        chat_template: Union[
            List[Union[LLMObsPromptChatTemplateItem, LLMObsPromptChatMessage, LLMObsPromptMessagePlaceholder]],
            UnsetType,
        ] = unset,
        config: Union[LLMObsPromptConfig, UnsetType] = unset,
        labels: Union[List[str], UnsetType] = unset,
        prompt_id: Union[str, UnsetType] = unset,
        prompt_version_uuid: Union[str, UnsetType] = unset,
        template: Union[str, UnsetType] = unset,
        version: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a flattened prompt version returned for SDK consumption. Exactly one of ``template`` and ``chat_template`` is returned. Empty ``config`` is omitted when configuration authoring is disabled for the organization. Non-empty saved configuration is always returned.

        :param chat_template: Chat template for this prompt version, as a list of messages and named message placeholders. Omitted for text templates.
            **Preview:** Message placeholders are available in Preview. To request access, contact `Datadog Support <https://www.datadoghq.com/support/>`_ or your Customer Success Manager.
        :type chat_template: [LLMObsPromptChatTemplateItem], optional

        :param config: Versioned prompt configuration is in Preview. To request access, contact `Datadog Support <https://www.datadoghq.com/support/>`_ or your Customer Success Manager. Customer-owned configuration delivered with a prompt version. Datadog stores and returns the object without interpolating it, validating provider-specific keys, or applying it to model calls. Do not include secrets.
        :type config: LLMObsPromptConfig, optional

        :param labels: Labels attached to the selected version. **Deprecated**.
        :type labels: [str], optional

        :param prompt_id: Customer-provided identifier of the prompt.
        :type prompt_id: str, optional

        :param prompt_version_uuid: Unique identifier of this prompt version.
        :type prompt_version_uuid: str, optional

        :param template: Text template for this prompt version. Omitted for chat templates.
        :type template: str, optional

        :param version: Version identifier for this prompt version. This is the sequential version number unless a user-supplied version identifier was set, in which case that identifier is used instead.
        :type version: str, optional
        """
        if chat_template is not unset:
            kwargs["chat_template"] = chat_template
        if config is not unset:
            kwargs["config"] = config
        if labels is not unset:
            kwargs["labels"] = labels
        if prompt_id is not unset:
            kwargs["prompt_id"] = prompt_id
        if prompt_version_uuid is not unset:
            kwargs["prompt_version_uuid"] = prompt_version_uuid
        if template is not unset:
            kwargs["template"] = template
        if version is not unset:
            kwargs["version"] = version
        super().__init__(kwargs)
