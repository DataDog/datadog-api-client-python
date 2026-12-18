# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_attributes import (
        ExperimentsHoldoutAnalysisPlanV2Attributes,
    )
    from datadog_api_client.v2.model.experiments_analysis_plan_write_v2_request_data_type import (
        ExperimentsAnalysisPlanWriteV2RequestDataType,
    )


class ExperimentsHoldoutAnalysisPlanV2RequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_attributes import (
            ExperimentsHoldoutAnalysisPlanV2Attributes,
        )
        from datadog_api_client.v2.model.experiments_analysis_plan_write_v2_request_data_type import (
            ExperimentsAnalysisPlanWriteV2RequestDataType,
        )

        return {
            "attributes": (ExperimentsHoldoutAnalysisPlanV2Attributes,),
            "id": (UUID,),
            "type": (ExperimentsAnalysisPlanWriteV2RequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ExperimentsHoldoutAnalysisPlanV2Attributes,
        id: UUID,
        type: ExperimentsAnalysisPlanWriteV2RequestDataType,
        **kwargs,
    ):
        """
        Holdout analysis plan update resource object.

        :param attributes: Shared statistical analysis settings for both holdout phases.
        :type attributes: ExperimentsHoldoutAnalysisPlanV2Attributes

        :param id: UUID of the holdout. Must match ``holdout_id`` in the path.
        :type id: UUID

        :param type: Analysis plans resource type.
        :type type: ExperimentsAnalysisPlanWriteV2RequestDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
