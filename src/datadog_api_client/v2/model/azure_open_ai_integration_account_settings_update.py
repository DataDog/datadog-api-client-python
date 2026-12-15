# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class AzureOpenAIIntegrationAccountSettingsUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "deployment_id": (str,),
            "model_version": (str,),
            "resource_id": (str,),
        }

    attribute_map = {
        "deployment_id": "deployment_id",
        "model_version": "model_version",
        "resource_id": "resource_id",
    }

    def __init__(
        self_,
        deployment_id: Union[str, UnsetType] = unset,
        model_version: Union[str, UnsetType] = unset,
        resource_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Settings for updating the Azure OpenAI integration account. Only the provided fields are changed.

        :param deployment_id: Name of the Azure OpenAI model deployment that Datadog calls for evaluations, as set when you deployed the model. The deployed model must support structured output.
        :type deployment_id: str, optional

        :param model_version: Azure OpenAI API version to use, as in the ``api-version`` query parameter of the deployment's Target URI. LLM Observability evaluations require structured output, which Azure OpenAI supports from API version ``2024-08-01-preview``.
        :type model_version: str, optional

        :param resource_id: Name of the Azure OpenAI resource, as in ``https://<resource-name>.openai.azure.com``. Only letters, digits, and hyphens are allowed. Any other value is rejected with a ``422`` response.
        :type resource_id: str, optional
        """
        if deployment_id is not unset:
            kwargs["deployment_id"] = deployment_id
        if model_version is not unset:
            kwargs["model_version"] = model_version
        if resource_id is not unset:
            kwargs["resource_id"] = resource_id
        super().__init__(kwargs)
