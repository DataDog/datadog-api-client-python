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
    from datadog_api_client.v2.model.rule_execution_lifecycle import RuleExecutionLifecycle


class RuleIncludedExecutionStateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_execution_lifecycle import RuleExecutionLifecycle

        return {
            "evaluation": (RuleExecutionLifecycle,),
            "indexing": (RuleExecutionLifecycle,),
        }

    attribute_map = {
        "evaluation": "evaluation",
        "indexing": "indexing",
    }

    def __init__(
        self_,
        evaluation: Union[RuleExecutionLifecycle, UnsetType] = unset,
        indexing: Union[RuleExecutionLifecycle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a rule execution state.

        :param evaluation: The latest run of one step of a rule execution. ``evaluation`` computes the outcomes of the rule; ``indexing`` makes them visible in scores and campaigns.
        :type evaluation: RuleExecutionLifecycle, optional

        :param indexing: The latest run of one step of a rule execution. ``evaluation`` computes the outcomes of the rule; ``indexing`` makes them visible in scores and campaigns.
        :type indexing: RuleExecutionLifecycle, optional
        """
        if evaluation is not unset:
            kwargs["evaluation"] = evaluation
        if indexing is not unset:
            kwargs["indexing"] = indexing
        super().__init__(kwargs)
