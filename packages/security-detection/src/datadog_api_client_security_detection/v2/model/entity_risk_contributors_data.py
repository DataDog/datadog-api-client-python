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
    from datadog_api_client_security_detection.v2.model.entity_risk_contributors_attributes import (
        EntityRiskContributorsAttributes,
    )
    from datadog_api_client_security_detection.v2.model.entity_risk_contributors_type import EntityRiskContributorsType


class EntityRiskContributorsData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.entity_risk_contributors_attributes import (
            EntityRiskContributorsAttributes,
        )
        from datadog_api_client_security_detection.v2.model.entity_risk_contributors_type import (
            EntityRiskContributorsType,
        )

        return {
            "attributes": (EntityRiskContributorsAttributes,),
            "id": (str,),
            "type": (EntityRiskContributorsType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: EntityRiskContributorsAttributes, id: str, type: EntityRiskContributorsType, **kwargs
    ):
        """
        The contributors to an entity's risk score.

        :param attributes: Attributes describing what contributes to an entity's risk score.
        :type attributes: EntityRiskContributorsAttributes

        :param id: Unique identifier for the entity.
        :type id: str

        :param type: Resource type.
        :type type: EntityRiskContributorsType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
