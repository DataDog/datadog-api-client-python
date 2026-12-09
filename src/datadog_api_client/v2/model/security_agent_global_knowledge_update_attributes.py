# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentGlobalKnowledgeUpdateAttributes(ModelNormal):
    validations = {
        "content": {
            "max_length": 10000,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "content": (str,),
        }

    attribute_map = {
        "content": "content",
    }

    def __init__(self_, content: str, **kwargs):
        """
        Attributes for updating the organization's global knowledge document.

        :param content: New global knowledge content (maximum 10,000 bytes). Pass an empty string to clear the document.
        :type content: str
        """
        super().__init__(kwargs)

        self_.content = content
