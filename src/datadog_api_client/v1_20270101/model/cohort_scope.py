# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.cohort_scope_target import CohortScopeTarget
    from datadog_api_client.v1_20270101.model.cohort_scope_type import CohortScopeType
    from datadog_api_client.v1_20270101.model.cohort_scope_target_index import CohortScopeTargetIndex
    from datadog_api_client.v1_20270101.model.cohort_scope_target_aggregation import CohortScopeTargetAggregation


class CohortScope(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.cohort_scope_target import CohortScopeTarget
        from datadog_api_client.v1_20270101.model.cohort_scope_type import CohortScopeType

        return {
            "target": (CohortScopeTarget,),
            "type": (CohortScopeType,),
        }

    attribute_map = {
        "target": "target",
        "type": "type",
    }

    def __init__(
        self_,
        target: Union[CohortScopeTarget, CohortScopeTargetIndex, CohortScopeTargetAggregation],
        type: CohortScopeType,
        **kwargs,
    ):
        """
        Specifies a computation scope targeting an entire cohort (row-level computation).
        This can be either a specific cohort index or a weighted average of all cohorts.

        :param target: Cohort Scope Target.
        :type target: CohortScopeTarget

        :param type: Type discriminator.
        :type type: CohortScopeType
        """
        super().__init__(kwargs)

        self_.target = target
        self_.type = type
