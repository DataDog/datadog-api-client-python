# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class AWSMetricNameFilters(ModelComposed):
    def __init__(self, **kwargs):
        """
        AWS CloudWatch metric name filter for a single namespace.
        Exactly one of ``include_only`` or ``exclude_only`` must be set.

        :param include_only: Include only metric names matching one of these patterns.
        :type include_only: [str]

        :param namespace: The AWS CloudWatch namespace to which this metric name filter applies.
        :type namespace: str

        :param exclude_only: Exclude metric names matching one of these patterns.
        :type exclude_only: [str]
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filters_include_only import (
            AWSMetricNameFiltersIncludeOnly,
        )
        from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filters_exclude_only import (
            AWSMetricNameFiltersExcludeOnly,
        )

        return {
            "oneOf": [
                AWSMetricNameFiltersIncludeOnly,
                AWSMetricNameFiltersExcludeOnly,
            ],
        }
