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
    from datadog_api_client_rum.v2.model.teams_ownership_mapping_response_data import TeamsOwnershipMappingResponseData


class TeamsOwnershipMappingResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.teams_ownership_mapping_response_data import (
            TeamsOwnershipMappingResponseData,
        )

        return {
            "data": (TeamsOwnershipMappingResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: TeamsOwnershipMappingResponseData, **kwargs):
        """
        The response body for a single teams ownership mapping.

        :param data: The JSON:API data envelope for a teams ownership mapping.
        :type data: TeamsOwnershipMappingResponseData
        """
        super().__init__(kwargs)

        self_.data = data
