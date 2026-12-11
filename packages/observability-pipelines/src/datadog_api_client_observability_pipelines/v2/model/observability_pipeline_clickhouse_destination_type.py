# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineClickhouseDestinationType(ModelSimple):
    """
    The destination type. The value must be `clickhouse`.

    :param value: If omitted defaults to "clickhouse". Must be one of ["clickhouse"].
    :type value: str
    """

    allowed_values = {
        "clickhouse",
    }
    CLICKHOUSE: ClassVar["ObservabilityPipelineClickhouseDestinationType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineClickhouseDestinationType.CLICKHOUSE = ObservabilityPipelineClickhouseDestinationType("clickhouse")
