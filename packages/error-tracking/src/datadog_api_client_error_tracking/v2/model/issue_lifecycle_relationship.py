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
    from datadog_api_client_error_tracking.v2.model.issue_lifecycle_event_reference import IssueLifecycleEventReference


class IssueLifecycleRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_lifecycle_event_reference import (
            IssueLifecycleEventReference,
        )

        return {
            "data": ([IssueLifecycleEventReference],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[IssueLifecycleEventReference], **kwargs):
        """
        Relationship between the issue and the events Error Tracking recorded on it.
        Returned when ``lifecycle`` is included.
        Comments and other activity on the issue's case are in the case timeline,
        ``GET /api/v2/cases/{case_id}/timelines`` , where ``case_id`` is the ID in the ``case`` relationship.

        :param data: Events in the issue's life cycle, newest first.
        :type data: [IssueLifecycleEventReference]
        """
        super().__init__(kwargs)

        self_.data = data
