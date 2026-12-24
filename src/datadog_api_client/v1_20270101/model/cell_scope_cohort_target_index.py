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
    from datadog_api_client.v1_20270101.model.cell_scope_cohort_target_index_type import CellScopeCohortTargetIndexType


class CellScopeCohortTargetIndex(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.cell_scope_cohort_target_index_type import (
            CellScopeCohortTargetIndexType,
        )

        return {
            "type": (CellScopeCohortTargetIndexType,),
            "value": (float,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: CellScopeCohortTargetIndexType, value: float, **kwargs):
        """
        Cell Scope Cohort Target Index.

        :param type: Index target discriminator for a cell-scope cohort target.
        :type type: CellScopeCohortTargetIndexType

        :param value: Value.
        :type value: float
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
