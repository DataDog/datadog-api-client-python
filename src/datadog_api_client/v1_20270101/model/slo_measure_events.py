# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloMeasureEvents(ModelSimple):
    """
    Metric SLOs are measured using a ratio of good events to total events
        (SLO Status = Good Events / Total Events * 100). For example, let's take a look
        at an example SLO definition: "99.9% of requests to <my service> return successfully"

        In this example, 'Good Events' refers to the count of successful requests to the service,
        and 'Bad Events' refers to the count of failed/error requests to the service.

    :param value: Must be one of ["good_events", "bad_events"].
    :type value: str
    """

    allowed_values = {
        "good_events",
        "bad_events",
    }
    GOOD_EVENTS: ClassVar["SloMeasureEvents"]
    BAD_EVENTS: ClassVar["SloMeasureEvents"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloMeasureEvents.GOOD_EVENTS = SloMeasureEvents("good_events")
SloMeasureEvents.BAD_EVENTS = SloMeasureEvents("bad_events")
