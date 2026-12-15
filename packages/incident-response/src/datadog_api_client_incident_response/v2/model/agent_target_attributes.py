# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class AgentTargetAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "display_name": (str,),
        }

    attribute_map = {
        "display_name": "display_name",
    }

    def __init__(self_, display_name: str, **kwargs):
        """
        Attributes of an agent escalation target. This feature is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.

        :param display_name: Server-defined display name of the agent target, currently ``Bits Investigation``. This feature is in preview and is subject to change. Contact `Datadog Support <https://docs.datadoghq.com/help/>`_ for access.
        :type display_name: str
        """
        super().__init__(kwargs)

        self_.display_name = display_name
