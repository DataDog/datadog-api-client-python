# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class UserJourneyFunnelQueryComputeMetric(ModelSimple):
    """
    User Journey Funnel Query Compute Metric.

    :param value: Must be one of ["@usr.id", "@session.id", "__dd.conversion_rate", "__dd.conversion"].
    :type value: str
    """

    allowed_values = {
        "@usr.id",
        "@session.id",
        "__dd.conversion_rate",
        "__dd.conversion",
    }
    USR_ID: ClassVar["UserJourneyFunnelQueryComputeMetric"]
    SESSION_ID: ClassVar["UserJourneyFunnelQueryComputeMetric"]
    DD_CONVERSION_RATE: ClassVar["UserJourneyFunnelQueryComputeMetric"]
    DD_CONVERSION: ClassVar["UserJourneyFunnelQueryComputeMetric"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


UserJourneyFunnelQueryComputeMetric.USR_ID = UserJourneyFunnelQueryComputeMetric("@usr.id")
UserJourneyFunnelQueryComputeMetric.SESSION_ID = UserJourneyFunnelQueryComputeMetric("@session.id")
UserJourneyFunnelQueryComputeMetric.DD_CONVERSION_RATE = UserJourneyFunnelQueryComputeMetric("__dd.conversion_rate")
UserJourneyFunnelQueryComputeMetric.DD_CONVERSION = UserJourneyFunnelQueryComputeMetric("__dd.conversion")
