# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_data import (
        ExperimentsHoldoutAnalysisPlanV2Data,
    )
    from datadog_api_client.v2.model.experiments_patch_experiment_v2_meta_dto import ExperimentsPatchExperimentV2MetaDTO


class ExperimentsHoldoutAnalysisPlanV2MutationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_analysis_plan_v2_data import (
            ExperimentsHoldoutAnalysisPlanV2Data,
        )
        from datadog_api_client.v2.model.experiments_patch_experiment_v2_meta_dto import (
            ExperimentsPatchExperimentV2MetaDTO,
        )

        return {
            "data": (ExperimentsHoldoutAnalysisPlanV2Data,),
            "meta": (ExperimentsPatchExperimentV2MetaDTO,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: ExperimentsHoldoutAnalysisPlanV2Data,
        meta: Union[ExperimentsPatchExperimentV2MetaDTO, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response containing the saved holdout analysis plan and pipeline refresh metadata.

        :param data: Holdout analysis plan resource object.
        :type data: ExperimentsHoldoutAnalysisPlanV2Data

        :param meta: Refresh requirements and warnings returned by an experiment update.
        :type meta: ExperimentsPatchExperimentV2MetaDTO, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
