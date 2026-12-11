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
    from datadog_api_client_experiments.v2.model.experiments_traffic_summary_v2_dto_data import (
        ExperimentsTrafficSummaryV2DTOData,
    )


class ExperimentsTrafficSummaryV2DTO(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_experiments.v2.model.experiments_traffic_summary_v2_dto_data import (
            ExperimentsTrafficSummaryV2DTOData,
        )

        return {
            "data": (ExperimentsTrafficSummaryV2DTOData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsTrafficSummaryV2DTOData, **kwargs):
        """
        Response containing the experiment traffic summary.

        :param data: JSON:API resource containing the experiment traffic summary identity and fields.
        :type data: ExperimentsTrafficSummaryV2DTOData
        """
        super().__init__(kwargs)

        self_.data = data
