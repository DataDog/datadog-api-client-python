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
    from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_data import (
        ExperimentsHoldoutAnalysisPlanV2Data,
    )


class ExperimentsHoldoutAnalysisPlanV2Response(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_data import (
            ExperimentsHoldoutAnalysisPlanV2Data,
        )

        return {
            "data": (ExperimentsHoldoutAnalysisPlanV2Data,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsHoldoutAnalysisPlanV2Data, **kwargs):
        """
        Response containing the effective analysis plan for a holdout.

        :param data: Holdout analysis plan resource object.
        :type data: ExperimentsHoldoutAnalysisPlanV2Data
        """
        super().__init__(kwargs)

        self_.data = data
