# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class SecurityAgentInvestigationContextKnowledge(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "content": (str,),
            "explanation": (str,),
            "id": (str,),
        }

    attribute_map = {
        "content": "content",
        "explanation": "explanation",
        "id": "id",
    }

    def __init__(self_, content: str, id: str, explanation: Union[str, UnsetType] = unset, **kwargs):
        """
        An entry of the organization's context knowledge.

        :param content: The context knowledge.
        :type content: str

        :param explanation: How the entry applied to this investigation.
        :type explanation: str, optional

        :param id: ID of the context knowledge entry.
        :type id: str
        """
        if explanation is not unset:
            kwargs["explanation"] = explanation
        super().__init__(kwargs)

        self_.content = content
        self_.id = id
