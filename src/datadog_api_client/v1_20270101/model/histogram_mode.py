# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class HistogramMode(ModelSimple):
    """
    Indicates which mode to use for a metrics histogram query
        'distribution_metric' - the underlying metric is a distribution-type metric, which are stored in the backend as sketches. This is used by our Distribution Metrics feature: https://docs.datadoghq.com/graphing/metrics/distributions/
        'pre_binned_metric' - the underlying metric is a count-type metric, whose values contain counts of data points, and the metric is tagged with information about the value boundaries for each histogram bin. This form is used by some OTel distribution metrics integrations, for example.

    :param value: Must be one of ["distribution_metric", "pre_binned_metric"].
    :type value: str
    """

    allowed_values = {
        "distribution_metric",
        "pre_binned_metric",
    }
    DISTRIBUTION_METRIC: ClassVar["HistogramMode"]
    PRE_BINNED_METRIC: ClassVar["HistogramMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


HistogramMode.DISTRIBUTION_METRIC = HistogramMode("distribution_metric")
HistogramMode.PRE_BINNED_METRIC = HistogramMode("pre_binned_metric")
