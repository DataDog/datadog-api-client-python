# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_update_attributes import (
        AWSCloudAuthIntakeMappingUpdateAttributes,
    )
    from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_type import (
        AWSCloudAuthIntakeMappingType,
    )


class AWSCloudAuthIntakeMappingUpdateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_update_attributes import (
            AWSCloudAuthIntakeMappingUpdateAttributes,
        )
        from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_type import (
            AWSCloudAuthIntakeMappingType,
        )

        return {
            "attributes": (AWSCloudAuthIntakeMappingUpdateAttributes,),
            "id": (str,),
            "type": (AWSCloudAuthIntakeMappingType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: AWSCloudAuthIntakeMappingUpdateAttributes,
        type: AWSCloudAuthIntakeMappingType,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        AWS intake mapping update data.

        :param attributes: Attributes to update on an AWS cloud authentication intake mapping. At least one attribute must be provided.
        :type attributes: AWSCloudAuthIntakeMappingUpdateAttributes

        :param id: Optional unique identifier of the intake mapping. When provided, it must match the ``intake_mapping_id`` path parameter; a mismatch returns ``400 Bad Request``.
        :type id: str, optional

        :param type: Type identifier for AWS cloud authentication intake mapping.
        :type type: AWSCloudAuthIntakeMappingType
        """
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
