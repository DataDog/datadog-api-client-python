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
    from datadog_api_client_security_detection.v2.model.entity_risk_contributors_data import EntityRiskContributorsData


class EntityRiskContributorsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_contributors_data import (
            EntityRiskContributorsData,
        )

        return {
            "data": (EntityRiskContributorsData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: EntityRiskContributorsData, **kwargs):
        """
        Response containing the contributors to an entity's risk score.

        :param data: The contributors to an entity's risk score.
        :type data: EntityRiskContributorsData
        """
        super().__init__(kwargs)

        self_.data = data
