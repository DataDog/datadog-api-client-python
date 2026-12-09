# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentActionConnectionType(ModelSimple):
    """
    Resource type for an external tool action connection binding.

    :param value: If omitted defaults to "action_connection_binding". Must be one of ["action_connection_binding"].
    :type value: str
    """

    allowed_values = {
        "action_connection_binding",
    }
    ACTION_CONNECTION_BINDING: ClassVar["SecurityAgentActionConnectionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SecurityAgentActionConnectionType.ACTION_CONNECTION_BINDING = SecurityAgentActionConnectionType(
    "action_connection_binding"
)
