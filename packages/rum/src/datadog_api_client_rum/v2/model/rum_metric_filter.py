# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class RumMetricFilter(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "query": (str,),
        }

    attribute_map = {
        "query": "query",
    }

    def __init__(self_, **kwargs):
        """
        The RUM-based metric filter. Events matching this filter are aggregated in this metric. The ``event_type`` filter is added automatically.

        :param query: The search query, following the `RUM search syntax <https://docs.datadoghq.com/real_user_monitoring/explorer/search_syntax/>`_.
            Do not include a ``@type`` filter, it is derived from ``event_type``.
            It must not contain invisible or control characters such as non-breaking or zero-width spaces.
            When updating a metric, an empty query leaves the filter unchanged.
        :type query: str
        """
        super().__init__(kwargs)
        query = kwargs.get("query", "*")

        self_.query = query
