# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_service_level_objectives.v2.model.slo_status_data import SloStatusData


class SloStatusResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_service_level_objectives.v2.model.slo_status_data import SloStatusData

        return {
            "data": (SloStatusData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SloStatusData, **kwargs):
        """
        The SLO status response.

        :param data: The data portion of the SLO status response.
        :type data: SloStatusData
        """
        super().__init__(kwargs)

        self_.data = data
