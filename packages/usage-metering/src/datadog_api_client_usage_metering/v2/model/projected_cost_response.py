# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_usage_metering.v2.model.projected_cost import ProjectedCost


class ProjectedCostResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_usage_metering.v2.model.projected_cost import ProjectedCost

        return {
            "data": ([ProjectedCost],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[List[ProjectedCost], UnsetType] = unset, **kwargs):
        """
        Projected Cost response.

        :param data: Response containing Projected Cost.
        :type data: [ProjectedCost], optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
