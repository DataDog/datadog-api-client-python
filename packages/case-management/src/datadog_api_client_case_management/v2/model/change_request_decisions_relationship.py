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
    from datadog_api_client_case_management.v2.model.change_request_decision_relationship_data import (
        ChangeRequestDecisionRelationshipData,
    )


class ChangeRequestDecisionsRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.change_request_decision_relationship_data import (
            ChangeRequestDecisionRelationshipData,
        )

        return {
            "data": ([ChangeRequestDecisionRelationshipData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[ChangeRequestDecisionRelationshipData], **kwargs):
        """
        Relationship to change request decisions.

        :param data: Array of decision relationship data.
        :type data: [ChangeRequestDecisionRelationshipData]
        """
        super().__init__(kwargs)

        self_.data = data
