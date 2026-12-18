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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data_attributes import (
        ExperimentsHoldoutResultsRefreshV2DTODataAttributes,
    )
    from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data_type import (
        ExperimentsHoldoutResultsRefreshV2DTODataType,
    )


class ExperimentsHoldoutResultsRefreshV2DTOData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data_attributes import (
            ExperimentsHoldoutResultsRefreshV2DTODataAttributes,
        )
        from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data_type import (
            ExperimentsHoldoutResultsRefreshV2DTODataType,
        )

        return {
            "attributes": (ExperimentsHoldoutResultsRefreshV2DTODataAttributes,),
            "id": (UUID,),
            "type": (ExperimentsHoldoutResultsRefreshV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: UUID,
        type: ExperimentsHoldoutResultsRefreshV2DTODataType,
        attributes: Union[ExperimentsHoldoutResultsRefreshV2DTODataAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        Holdout results refresh resource object.

        :param attributes: Attributes of a holdout results refresh acknowledgement.
        :type attributes: ExperimentsHoldoutResultsRefreshV2DTODataAttributes, optional

        :param id: UUID of the holdout whose refresh was queued.
        :type id: UUID

        :param type: Holdout results refresh resource type.
        :type type: ExperimentsHoldoutResultsRefreshV2DTODataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
