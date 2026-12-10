# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SecurityAgentGroupingSettingsVersion(ModelSimple):
    """
    Schema version for grouping settings.

    :param value: If omitted defaults to 1. Must be one of [1].
    :type value: int
    """

    allowed_values = {
        1,
    }
    ONE: ClassVar["SecurityAgentGroupingSettingsVersion"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (int,),
        }


SecurityAgentGroupingSettingsVersion.ONE = SecurityAgentGroupingSettingsVersion(1)
