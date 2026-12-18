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
    from datadog_api_client.v2.model.experiments_attach_experiment_holdout_v2_request_data import (
        ExperimentsAttachExperimentHoldoutV2RequestData,
    )


class ExperimentsAttachExperimentHoldoutV2Request(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_attach_experiment_holdout_v2_request_data import (
            ExperimentsAttachExperimentHoldoutV2RequestData,
        )

        return {
            "data": (ExperimentsAttachExperimentHoldoutV2RequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsAttachExperimentHoldoutV2RequestData, **kwargs):
        """
        Request to attach a holdout to an experiment.

        :param data: Resource identifier of the holdout to attach.
        :type data: ExperimentsAttachExperimentHoldoutV2RequestData
        """
        super().__init__(kwargs)

        self_.data = data
