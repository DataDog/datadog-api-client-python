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
    from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data_attributes import (
        ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes,
    )
    from datadog_api_client.v2.model.experiments_experiment_holdout_order_v2_dto_data_type import (
        ExperimentsExperimentHoldoutOrderV2DTODataType,
    )


class ExperimentsUpdateExperimentHoldoutOrderV2RequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_update_experiment_holdout_order_v2_request_data_attributes import (
            ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes,
        )
        from datadog_api_client.v2.model.experiments_experiment_holdout_order_v2_dto_data_type import (
            ExperimentsExperimentHoldoutOrderV2DTODataType,
        )

        return {
            "attributes": (ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes,),
            "type": (ExperimentsExperimentHoldoutOrderV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes,
        type: ExperimentsExperimentHoldoutOrderV2DTODataType,
        **kwargs,
    ):
        """
        Holdout order resource object.

        :param attributes: Complete ordered list of active managed selective holdout UUIDs.
        :type attributes: ExperimentsUpdateExperimentHoldoutOrderV2RequestDataAttributes

        :param type: Experiment holdout order resource type.
        :type type: ExperimentsExperimentHoldoutOrderV2DTODataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
