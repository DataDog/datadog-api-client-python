# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class MetricTagAggregationEstimateStatus(ModelSimple):
    """
    Why an estimate was or wasn't computed. Only `ok` carries cardinalities.
        - `unsupported_metric_type`: Agent-side tag aggregation only applies to distributions and rates.
        - `no_tag_configuration`: the metric has no tag configuration, or an empty exclude list, so there is nothing to aggregate away.
        - `recently_configured`: the tag configuration changed inside the estimation window.
        - `no_ingested_volume`: the metric reported no Ingested cardinality over the last hour.
        - `no_cardinality_data`: the estimator had no data for the metric over the estimation window.
        - `metric_not_found`: the metric doesn't exist.
        - `error`: the estimate failed or didn't finish in time; retrying may succeed.

    :param value: Must be one of ["ok", "unsupported_metric_type", "no_tag_configuration", "recently_configured", "no_ingested_volume", "no_cardinality_data", "metric_not_found", "error"].
    :type value: str
    """

    allowed_values = {
        "ok",
        "unsupported_metric_type",
        "no_tag_configuration",
        "recently_configured",
        "no_ingested_volume",
        "no_cardinality_data",
        "metric_not_found",
        "error",
    }
    OK: ClassVar["MetricTagAggregationEstimateStatus"]
    UNSUPPORTED_METRIC_TYPE: ClassVar["MetricTagAggregationEstimateStatus"]
    NO_TAG_CONFIGURATION: ClassVar["MetricTagAggregationEstimateStatus"]
    RECENTLY_CONFIGURED: ClassVar["MetricTagAggregationEstimateStatus"]
    NO_INGESTED_VOLUME: ClassVar["MetricTagAggregationEstimateStatus"]
    NO_CARDINALITY_DATA: ClassVar["MetricTagAggregationEstimateStatus"]
    METRIC_NOT_FOUND: ClassVar["MetricTagAggregationEstimateStatus"]
    ERROR: ClassVar["MetricTagAggregationEstimateStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


MetricTagAggregationEstimateStatus.OK = MetricTagAggregationEstimateStatus("ok")
MetricTagAggregationEstimateStatus.UNSUPPORTED_METRIC_TYPE = MetricTagAggregationEstimateStatus(
    "unsupported_metric_type"
)
MetricTagAggregationEstimateStatus.NO_TAG_CONFIGURATION = MetricTagAggregationEstimateStatus("no_tag_configuration")
MetricTagAggregationEstimateStatus.RECENTLY_CONFIGURED = MetricTagAggregationEstimateStatus("recently_configured")
MetricTagAggregationEstimateStatus.NO_INGESTED_VOLUME = MetricTagAggregationEstimateStatus("no_ingested_volume")
MetricTagAggregationEstimateStatus.NO_CARDINALITY_DATA = MetricTagAggregationEstimateStatus("no_cardinality_data")
MetricTagAggregationEstimateStatus.METRIC_NOT_FOUND = MetricTagAggregationEstimateStatus("metric_not_found")
MetricTagAggregationEstimateStatus.ERROR = MetricTagAggregationEstimateStatus("error")
