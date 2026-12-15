# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineMetricTagsProcessorRuleMode(ModelSimple):
    """
    The processing mode for tag filtering.

    :param value: If omitted defaults to "filter". Must be one of ["filter"].
    :type value: str
    """

    allowed_values = {
        "filter",
    }
    FILTER: ClassVar["ObservabilityPipelineMetricTagsProcessorRuleMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineMetricTagsProcessorRuleMode.FILTER = ObservabilityPipelineMetricTagsProcessorRuleMode("filter")
