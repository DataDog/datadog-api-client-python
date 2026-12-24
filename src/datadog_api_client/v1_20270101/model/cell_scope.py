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
    from datadog_api_client.v1_20270101.model.cell_scope_cohort_target import CellScopeCohortTarget
    from datadog_api_client.v1_20270101.model.cell_scope_return_period_target import CellScopeReturnPeriodTarget
    from datadog_api_client.v1_20270101.model.cell_scope_type import CellScopeType
    from datadog_api_client.v1_20270101.model.cell_scope_cohort_target_index import CellScopeCohortTargetIndex
    from datadog_api_client.v1_20270101.model.cell_scope_cohort_target_aggregation import (
        CellScopeCohortTargetAggregation,
    )


class CellScope(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.cell_scope_cohort_target import CellScopeCohortTarget
        from datadog_api_client.v1_20270101.model.cell_scope_return_period_target import CellScopeReturnPeriodTarget
        from datadog_api_client.v1_20270101.model.cell_scope_type import CellScopeType

        return {
            "cohort_target": (CellScopeCohortTarget,),
            "return_period_target": (CellScopeReturnPeriodTarget,),
            "type": (CellScopeType,),
        }

    attribute_map = {
        "cohort_target": "cohort_target",
        "return_period_target": "return_period_target",
        "type": "type",
    }

    def __init__(
        self_,
        cohort_target: Union[CellScopeCohortTarget, CellScopeCohortTargetIndex, CellScopeCohortTargetAggregation],
        return_period_target: CellScopeReturnPeriodTarget,
        type: CellScopeType,
        **kwargs,
    ):
        """
        Specifies a computation scope targeting a specific retention cell (cohort/return-period combination).

        :param cohort_target: Cell Scope Cohort Target.
        :type cohort_target: CellScopeCohortTarget

        :param return_period_target: Cell Scope Return Period Target.
        :type return_period_target: CellScopeReturnPeriodTarget

        :param type: Type discriminator.
        :type type: CellScopeType
        """
        super().__init__(kwargs)

        self_.cohort_target = cohort_target
        self_.return_period_target = return_period_target
        self_.type = type
