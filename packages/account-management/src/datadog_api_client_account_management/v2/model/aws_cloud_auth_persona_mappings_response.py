# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_account_management.v2.model.aws_cloud_auth_persona_mapping_data_response import (
        AWSCloudAuthPersonaMappingDataResponse,
    )


class AWSCloudAuthPersonaMappingsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.aws_cloud_auth_persona_mapping_data_response import (
            AWSCloudAuthPersonaMappingDataResponse,
        )

        return {
            "data": ([AWSCloudAuthPersonaMappingDataResponse],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[AWSCloudAuthPersonaMappingDataResponse], **kwargs):
        """
        Response containing a list of AWS cloud authentication persona mappings

        :param data: List of AWS cloud authentication persona mappings
        :type data: [AWSCloudAuthPersonaMappingDataResponse]
        """
        super().__init__(kwargs)

        self_.data = data
