# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineXsiamDestinationType(ModelSimple):
    """
    The destination type. The value should always be `xsiam`.

    :param value: If omitted defaults to "xsiam". Must be one of ["xsiam"].
    :type value: str
    """

    allowed_values = {
        "xsiam",
    }
    XSIAM: ClassVar["ObservabilityPipelineXsiamDestinationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineXsiamDestinationType.XSIAM = ObservabilityPipelineXsiamDestinationType("xsiam")
