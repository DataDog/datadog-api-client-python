"""
Create an Agent Observability prompt returns "OK" response
"""

from os import environ
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.agent_observability_api import AgentObservabilityApi
from datadog_api_client.v2.model.llm_obs_create_prompt_data import LLMObsCreatePromptData
from datadog_api_client.v2.model.llm_obs_create_prompt_data_attributes import LLMObsCreatePromptDataAttributes
from datadog_api_client.v2.model.llm_obs_create_prompt_request import LLMObsCreatePromptRequest
from datadog_api_client.v2.model.llm_obs_prompt_config import LLMObsPromptConfig
from datadog_api_client.v2.model.llm_obs_prompt_type import LLMObsPromptType
from datadog_api_client.v2.model.llm_obs_prompt_version_label import LLMObsPromptVersionLabel

body = LLMObsCreatePromptRequest(
    data=LLMObsCreatePromptData(
        type=LLMObsPromptType.PROMPT_TEMPLATES,
        attributes=LLMObsCreatePromptDataAttributes(
            prompt_id="customer-support-assistant",
            template="You are a helpful assistant for {{audience}}.",
            config=LLMObsPromptConfig(
                [("model", "provider-model"), ("temperature", "0.2"), ("response_format", "{'type': 'json_object'}")]
            ),
            labels=[
                LLMObsPromptVersionLabel.PRODUCTION,
            ],
            env_ids=[],
        ),
    ),
)

configuration = Configuration()
configuration.access_token = environ["DD_BEARER_TOKEN"]
with ApiClient(configuration) as api_client:
    api_instance = AgentObservabilityApi(api_client)
    response = api_instance.create_llm_obs_prompt(body=body)

    print(response)
