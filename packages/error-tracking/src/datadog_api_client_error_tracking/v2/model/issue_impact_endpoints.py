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
    from datadog_api_client_error_tracking.v2.model.issue_impact_endpoint import IssueImpactEndpoint


class IssueImpactEndpoints(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_impact_endpoint import IssueImpactEndpoint

        return {
            "distinct_count": (int,),
            "top": ([IssueImpactEndpoint],),
        }

    attribute_map = {
        "distinct_count": "distinct_count",
        "top": "top",
    }

    def __init__(self_, distinct_count: int, top: List[IssueImpactEndpoint], **kwargs):
        """
        Endpoints whose traces have the issue's errors, identified by each trace's root span.

        :param distinct_count: Number of distinct endpoints affected by the issue in the time window.
        :type distinct_count: int

        :param top: Up to five endpoints with the most errors, most affected first.
        :type top: [IssueImpactEndpoint]
        """
        super().__init__(kwargs)

        self_.distinct_count = distinct_count
        self_.top = top
