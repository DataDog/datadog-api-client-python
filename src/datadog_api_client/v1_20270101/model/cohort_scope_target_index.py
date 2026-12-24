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
    from datadog_api_client.v1_20270101.model.cohort_scope_target_index_type import CohortScopeTargetIndexType


class CohortScopeTargetIndex(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.cohort_scope_target_index_type import CohortScopeTargetIndexType

        return {
            "type": (CohortScopeTargetIndexType,),
            "value": (float,),
        }

    attribute_map = {
        "type": "type",
        "value": "value",
    }

    def __init__(self_, type: CohortScopeTargetIndexType, value: float, **kwargs):
        """
        Cohort Scope Target Index.

        :param type: Index target discriminator for a cohort scope target.
        :type type: CohortScopeTargetIndexType

        :param value: Value.
        :type value: float
        """
        super().__init__(kwargs)

        self_.type = type
        self_.value = value
