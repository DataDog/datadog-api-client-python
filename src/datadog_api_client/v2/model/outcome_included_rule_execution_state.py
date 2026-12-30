# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.outcome_included_rule_execution_state_data import (
        OutcomeIncludedRuleExecutionStateData,
    )


class OutcomeIncludedRuleExecutionState(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcome_included_rule_execution_state_data import (
            OutcomeIncludedRuleExecutionStateData,
        )

        return {
            "data": (OutcomeIncludedRuleExecutionStateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[OutcomeIncludedRuleExecutionStateData, UnsetType] = unset, **kwargs):
        """
        The execution state of the rule, returned with ``include=rule,execution_state``. The resource is in ``included``.

        :param data: A reference to a rule execution state.
        :type data: OutcomeIncludedRuleExecutionStateData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
