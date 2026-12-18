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
    from datadog_api_client.v2.model.experiments_experiment_holdout_v2_dto_data_type import (
        ExperimentsExperimentHoldoutV2DTODataType,
    )


class ExperimentsAttachExperimentHoldoutV2RequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_experiment_holdout_v2_dto_data_type import (
            ExperimentsExperimentHoldoutV2DTODataType,
        )

        return {
            "id": (UUID,),
            "type": (ExperimentsExperimentHoldoutV2DTODataType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: UUID, type: ExperimentsExperimentHoldoutV2DTODataType, **kwargs):
        """
        Resource identifier of the holdout to attach.

        :param id: UUID of the holdout to attach.
        :type id: UUID

        :param type: Experiment holdout resource type.
        :type type: ExperimentsExperimentHoldoutV2DTODataType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
