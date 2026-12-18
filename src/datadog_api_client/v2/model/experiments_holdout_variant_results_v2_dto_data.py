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
    from datadog_api_client.v2.model.experiments_holdout_variant_results_v2_dto_data_attributes import (
        ExperimentsHoldoutVariantResultsV2DTODataAttributes,
    )
    from datadog_api_client.v2.model.experiments_holdout_variant_results_v2_dto_data_type import (
        ExperimentsHoldoutVariantResultsV2DTODataType,
    )


class ExperimentsHoldoutVariantResultsV2DTOData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_variant_results_v2_dto_data_attributes import (
            ExperimentsHoldoutVariantResultsV2DTODataAttributes,
        )
        from datadog_api_client.v2.model.experiments_holdout_variant_results_v2_dto_data_type import (
            ExperimentsHoldoutVariantResultsV2DTODataType,
        )

        return {
            "attributes": (ExperimentsHoldoutVariantResultsV2DTODataAttributes,),
            "id": (str,),
            "type": (ExperimentsHoldoutVariantResultsV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ExperimentsHoldoutVariantResultsV2DTODataType,
        attributes: Union[ExperimentsHoldoutVariantResultsV2DTODataAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        JSON:API resource containing a holdout variant result.

        :param attributes: Statistical results for one holdout variant.
        :type attributes: ExperimentsHoldoutVariantResultsV2DTODataAttributes, optional

        :param id: Identifier of the holdout variant result ( ``{holdout_id}:{phase}:{variant_key}`` ).
        :type id: str

        :param type: Holdout variant results resource type.
        :type type: ExperimentsHoldoutVariantResultsV2DTODataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
