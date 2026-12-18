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
    from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data import (
        ExperimentsUpdateExperimentHoldoutOrderV2RequestData,
    )


class ExperimentsUpdateExperimentHoldoutOrderV2Request(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data import (
            ExperimentsUpdateExperimentHoldoutOrderV2RequestData,
        )

        return {
            "data": (ExperimentsUpdateExperimentHoldoutOrderV2RequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsUpdateExperimentHoldoutOrderV2RequestData, **kwargs):
        """
        Request to update a draft experiment's holdout evaluation order.

        :param data: Holdout order resource object.
        :type data: ExperimentsUpdateExperimentHoldoutOrderV2RequestData
        """
        super().__init__(kwargs)

        self_.data = data
