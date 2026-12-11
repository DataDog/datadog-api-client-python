# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class OnCallPageServiceNowIncidentType(ModelSimple):
    """
    ServiceNow incident resource type.

    :param value: If omitted defaults to "service_now_incidents". Must be one of ["service_now_incidents"].
    :type value: str
    """

    allowed_values = {
        "service_now_incidents",
    }
    SERVICE_NOW_INCIDENTS: ClassVar["OnCallPageServiceNowIncidentType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


OnCallPageServiceNowIncidentType.SERVICE_NOW_INCIDENTS = OnCallPageServiceNowIncidentType("service_now_incidents")
