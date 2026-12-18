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


class OpenAIComplianceIntegrationAccountSettingsUpdate(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "openai_compliance_workspace_id": (str,),
        }

    attribute_map = {
        "openai_compliance_workspace_id": "openai_compliance_workspace_id",
    }

    def __init__(self_, openai_compliance_workspace_id: Union[str, UnsetType] = unset, **kwargs):
        """
        Settings for updating the OpenAI Compliance integration account. Only the provided fields are changed.

        :param openai_compliance_workspace_id: ID of the ChatGPT workspace (a UUID), shown under **Workspace details** in the ChatGPT workspace settings. Use the workspace ID, not the organization ID. A value that is not a UUID is rejected with a ``422`` response.
        :type openai_compliance_workspace_id: str, optional
        """
        if openai_compliance_workspace_id is not unset:
            kwargs["openai_compliance_workspace_id"] = openai_compliance_workspace_id
        super().__init__(kwargs)
