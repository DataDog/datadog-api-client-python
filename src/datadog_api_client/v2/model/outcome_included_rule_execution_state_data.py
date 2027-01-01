# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rule_included_execution_state_type import RuleIncludedExecutionStateType


class OutcomeIncludedRuleExecutionStateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_execution_state_type import RuleIncludedExecutionStateType

        return {
            "id": (str,),
            "type": (RuleIncludedExecutionStateType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: RuleIncludedExecutionStateType, **kwargs):
        """
        A reference to a rule execution state.

        :param id: The unique ID for a scorecard rule.
        :type id: str

        :param type: The JSON:API type for a rule execution state.
        :type type: RuleIncludedExecutionStateType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
