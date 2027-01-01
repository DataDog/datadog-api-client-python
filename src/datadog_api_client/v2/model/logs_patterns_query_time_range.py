# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


class LogsPatternsQueryTimeRange(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "_from": (datetime,),
            "to": (datetime,),
        }

    attribute_map = {
        "_from": "from",
        "to": "to",
    }

    def __init__(self_, _from: datetime, to: datetime, **kwargs):
        """
        Time range of the query, with relative bounds such as ``now-15m`` resolved when the query
        started. The time buckets split it into equal intervals: with ``n`` buckets, bucket ``i``
        (from ``0`` ) starts at ``from + i * (to - from) / n``.

        :param _from: Start of the time range, inclusive.
        :type _from: datetime

        :param to: End of the time range, exclusive.
        :type to: datetime
        """
        super().__init__(kwargs)

        self_._from = _from
        self_.to = to
