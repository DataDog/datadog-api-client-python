# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.ruleset_status_resp_data import RulesetStatusRespData


class RulesetStatusRespArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.ruleset_status_resp_data import RulesetStatusRespData

        return {
            "data": ([RulesetStatusRespData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[RulesetStatusRespData], **kwargs):
        """
        Processing statuses for all tag pipeline rulesets in the specified organization.

        :param data: Processing status for a tag pipeline ruleset.
        :type data: [RulesetStatusRespData]
        """
        super().__init__(kwargs)

        self_.data = data
