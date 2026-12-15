# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


class CostRecommendationWindow(ModelNormal):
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
        The time range read: the request's ``from`` and ``to`` resolved to the millisecond (a fractional
        time rounds up), or their defaults. The range includes the events with ``from`` <= timestamp < ``to``.

        :param _from: Start of the range, inclusive.
        :type _from: datetime

        :param to: End of the range, exclusive.
        :type to: datetime
        """
        super().__init__(kwargs)

        self_._from = _from
        self_.to = to
