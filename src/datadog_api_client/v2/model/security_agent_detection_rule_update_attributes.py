# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityAgentDetectionRuleUpdateAttributes(ModelNormal):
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
        The new setting of a detection rule.

        :param enabled: ``true`` turns Bits Security Analyst on for the rule; a rule that is not eligible returns ``400``. ``false``
            turns it off, for any rule in the list.
        :type enabled: bool
        """
        super().__init__(kwargs)

        self_.enabled = enabled
