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
    from datadog_api_client.v2.model.experiments_update_holdout_v2_request_data_attributes import (
        ExperimentsUpdateHoldoutV2RequestDataAttributes,
    )
    from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType


class ExperimentsUpdateHoldoutV2RequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_update_holdout_v2_request_data_attributes import (
            ExperimentsUpdateHoldoutV2RequestDataAttributes,
        )
        from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType

        return {
            "attributes": (ExperimentsUpdateHoldoutV2RequestDataAttributes,),
            "id": (UUID,),
            "type": (ExperimentsHoldoutV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ExperimentsUpdateHoldoutV2RequestDataAttributes,
        id: UUID,
        type: ExperimentsHoldoutV2DTODataType,
        **kwargs,
    ):
        """
        Holdout update resource object.

        :param attributes: Fields to update on a holdout. Omitted fields do not change; supplied lists replace their contents.
        :type attributes: ExperimentsUpdateHoldoutV2RequestDataAttributes

        :param id: UUID of the holdout. Must match ``holdout_id`` in the path.
        :type id: UUID

        :param type: Holdouts resource type.
        :type type: ExperimentsHoldoutV2DTODataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
