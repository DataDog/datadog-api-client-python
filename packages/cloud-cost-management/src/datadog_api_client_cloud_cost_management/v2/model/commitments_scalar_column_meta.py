# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.commitments_unit import CommitmentsUnit


class CommitmentsScalarColumnMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.commitments_unit import CommitmentsUnit

        return {
            "unit": (CommitmentsUnit,),
        }

    attribute_map = {
        "unit": "unit",
    }

    def __init__(self_, unit: Union[CommitmentsUnit, none_type], **kwargs):
        """
        Metadata for a scalar column, including unit information.

        :param unit: Unit metadata for a numeric metric. Unset fields are omitted, and the unit is ``null`` when it is unknown.
        :type unit: CommitmentsUnit, none_type
        """
        super().__init__(kwargs)

        self_.unit = unit
