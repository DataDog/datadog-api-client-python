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
    from datadog_api_client_code_security.v2.model.get_multiple_rulesets_response_data import (
        GetMultipleRulesetsResponseData,
    )


class GetMultipleRulesetsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.get_multiple_rulesets_response_data import (
            GetMultipleRulesetsResponseData,
        )

        return {
            "data": (GetMultipleRulesetsResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GetMultipleRulesetsResponseData, **kwargs):
        """
        The response payload for the get-multiple-rulesets endpoint, containing the requested rulesets and their rules.

        :param data: The primary data object in the get-multiple-rulesets response, containing the response attributes and resource type.
        :type data: GetMultipleRulesetsResponseData
        """
        super().__init__(kwargs)

        self_.data = data
