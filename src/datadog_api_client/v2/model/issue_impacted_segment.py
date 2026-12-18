# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class IssueImpactedSegment(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "distinct_count": (int,),
            "error_count": (int,),
            "id": (str,),
            "name": (str,),
        }

    attribute_map = {
        "distinct_count": "distinct_count",
        "error_count": "error_count",
        "id": "id",
        "name": "name",
    }

    def __init__(self_, distinct_count: int, error_count: int, id: str, name: str, **kwargs):
        """
        The affected accounts or users that belong to a Product Analytics segment.

        :param distinct_count: Exact number of distinct affected accounts or users of the segment.
        :type distinct_count: int

        :param error_count: Number of the issue's error events for the accounts or users of the segment.
        :type error_count: int

        :param id: Segment ID.
        :type id: str

        :param name: Segment name.
        :type name: str
        """
        super().__init__(kwargs)

        self_.distinct_count = distinct_count
        self_.error_count = error_count
        self_.id = id
        self_.name = name
