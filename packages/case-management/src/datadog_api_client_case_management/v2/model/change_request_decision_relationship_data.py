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
    from datadog_api_client_case_management.v2.model.change_request_decision_resource_type import (
        ChangeRequestDecisionResourceType,
    )


class ChangeRequestDecisionRelationshipData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.change_request_decision_resource_type import (
            ChangeRequestDecisionResourceType,
        )

        return {
            "id": (str,),
            "type": (ChangeRequestDecisionResourceType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: ChangeRequestDecisionResourceType, **kwargs):
        """
        Change request decision relationship data.

        :param id: The decision UUID.
        :type id: str

        :param type: Change request decision resource type.
        :type type: ChangeRequestDecisionResourceType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
