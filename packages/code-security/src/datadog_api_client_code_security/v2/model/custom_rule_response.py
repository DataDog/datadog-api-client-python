# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.custom_rule_response_data import CustomRuleResponseData


class CustomRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_rule_response_data import CustomRuleResponseData

        return {
            "data": (CustomRuleResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CustomRuleResponseData, **kwargs):
        """
        Response containing a single custom rule.

        :param data: Data object returned in a custom rule response, including its ID, type, and attributes.
        :type data: CustomRuleResponseData
        """
        super().__init__(kwargs)

        self_.data = data
