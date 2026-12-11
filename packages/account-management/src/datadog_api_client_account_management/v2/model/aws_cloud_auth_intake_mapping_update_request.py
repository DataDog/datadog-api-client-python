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
    from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_update_data import (
        AWSCloudAuthIntakeMappingUpdateData,
    )


class AWSCloudAuthIntakeMappingUpdateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.aws_cloud_auth_intake_mapping_update_data import (
            AWSCloudAuthIntakeMappingUpdateData,
        )

        return {
            "data": (AWSCloudAuthIntakeMappingUpdateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AWSCloudAuthIntakeMappingUpdateData, **kwargs):
        """
        Request to update an AWS cloud authentication intake mapping.

        :param data: AWS intake mapping update data.
        :type data: AWSCloudAuthIntakeMappingUpdateData
        """
        super().__init__(kwargs)

        self_.data = data
