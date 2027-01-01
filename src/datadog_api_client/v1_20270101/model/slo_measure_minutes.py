# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SloMeasureMinutes(ModelSimple):
    """
    Time Slice SLOs are measured by comparing the value of a metric to a threshold over
        discrete chunks of time ('time slices'), usually 5 min each. SLO Status is calculated
        with the formula: Good Minutes / Total Minutes * 100. For example, let's take a look at
        an example SLO definition: "p99 latency for <my service> is less than 500ms"

        In this example, 'Good Minutes' refers to the number of minutes where the p99 latency was
        less than 500ms for the service, and 'Bad Minutes' refers to the number of minutes where the
        p99 latency was over 500ms for the service.

        Monitor SLOs are computed similarly using monitor evaluation results, and thus share
        the same measurement types and units as time slice SLOs.

    :param value: Must be one of ["good_minutes", "bad_minutes"].
    :type value: str
    """

    allowed_values = {
        "good_minutes",
        "bad_minutes",
    }
    GOOD_MINUTES: ClassVar["SloMeasureMinutes"]
    BAD_MINUTES: ClassVar["SloMeasureMinutes"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SloMeasureMinutes.GOOD_MINUTES = SloMeasureMinutes("good_minutes")
SloMeasureMinutes.BAD_MINUTES = SloMeasureMinutes("bad_minutes")
