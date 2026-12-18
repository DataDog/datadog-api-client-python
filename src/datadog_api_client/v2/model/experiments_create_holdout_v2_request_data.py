# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_create_holdout_v2_request_data_attributes import (
        ExperimentsCreateHoldoutV2RequestDataAttributes,
    )
    from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType
    from datadog_api_client.v2.model.experiments_create_managed_holdout_v2_request_attributes import (
        ExperimentsCreateManagedHoldoutV2RequestAttributes,
    )
    from datadog_api_client.v2.model.experiments_create_external_holdout_v2_request_attributes import (
        ExperimentsCreateExternalHoldoutV2RequestAttributes,
    )


class ExperimentsCreateHoldoutV2RequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_create_holdout_v2_request_data_attributes import (
            ExperimentsCreateHoldoutV2RequestDataAttributes,
        )
        from datadog_api_client.v2.model.experiments_holdout_v2_dto_data_type import ExperimentsHoldoutV2DTODataType

        return {
            "attributes": (ExperimentsCreateHoldoutV2RequestDataAttributes,),
            "type": (ExperimentsHoldoutV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[
            ExperimentsCreateHoldoutV2RequestDataAttributes,
            ExperimentsCreateManagedHoldoutV2RequestAttributes,
            ExperimentsCreateExternalHoldoutV2RequestAttributes,
        ],
        type: ExperimentsHoldoutV2DTODataType,
        **kwargs,
    ):
        """
        Holdout creation resource object.

        :param attributes: Attributes for creating a holdout. ``uses_datadog_feature_flags`` defaults to ``true`` when omitted.
        :type attributes: ExperimentsCreateHoldoutV2RequestDataAttributes

        :param type: Holdouts resource type.
        :type type: ExperimentsHoldoutV2DTODataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
