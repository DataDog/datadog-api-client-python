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
    from datadog_api_client_experiments.v2.model.experiments_create_experiment_v2_request_data import (
        ExperimentsCreateExperimentV2RequestData,
    )


class ExperimentsCreateExperimentV2Request(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_experiments.v2.model.experiments_create_experiment_v2_request_data import (
            ExperimentsCreateExperimentV2RequestData,
        )

        return {
            "data": (ExperimentsCreateExperimentV2RequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsCreateExperimentV2RequestData, **kwargs):
        """
        Request to create an experiment draft.

        :param data: Experiment resource to create.
        :type data: ExperimentsCreateExperimentV2RequestData
        """
        super().__init__(kwargs)

        self_.data = data
