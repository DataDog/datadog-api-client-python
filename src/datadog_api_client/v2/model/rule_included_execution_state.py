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
    from datadog_api_client.v2.model.rule_included_execution_state_attributes import (
        RuleIncludedExecutionStateAttributes,
    )
    from datadog_api_client.v2.model.rule_included_execution_state_type import RuleIncludedExecutionStateType


class RuleIncludedExecutionState(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_included_execution_state_attributes import (
            RuleIncludedExecutionStateAttributes,
        )
        from datadog_api_client.v2.model.rule_included_execution_state_type import RuleIncludedExecutionStateType

        return {
            "attributes": (RuleIncludedExecutionStateAttributes,),
            "id": (str,),
            "type": (RuleIncludedExecutionStateType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: RuleIncludedExecutionStateType,
        attributes: Union[RuleIncludedExecutionStateAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The latest evaluation and indexing of a rule, returned with ``include=execution_state``.
        After a change to a rule, its outcomes are up to date once ``indexing`` has a ``completed_at`` later than the change, and ``evaluation`` too for a ``ddsql`` rule.
        Returned only for rules that have run at least once. Its ID is the ID of the rule.

        :param attributes: Attributes of a rule execution state.
        :type attributes: RuleIncludedExecutionStateAttributes, optional

        :param id: The unique ID for a scorecard rule.
        :type id: str

        :param type: The JSON:API type for a rule execution state.
        :type type: RuleIncludedExecutionStateType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
