# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class AWSNamespaceFilters(ModelComposed):
    def __init__(self, **kwargs):
        """
        AWS Metrics namespace filters. Defaults to ``exclude_only``.

        :param exclude_only: Exclude only these namespaces from metrics collection.
            Defaults to `["AWS/SQS", "AWS/ElasticMapReduce", "AWS/Usage"]`.
            `AWS/SQS`, `AWS/ElasticMapReduce`, and `AWS/Usage` are excluded by default
            to reduce your AWS CloudWatch costs from `GetMetricData` API calls.
        :type exclude_only: [str]

        :param include_only: Include only these namespaces.
        :type include_only: [str]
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
        from datadog_api_client_cloud_integrations.v2.model.aws_namespace_filters_exclude_only import (
            AWSNamespaceFiltersExcludeOnly,
        )
        from datadog_api_client_cloud_integrations.v2.model.aws_namespace_filters_include_only import (
            AWSNamespaceFiltersIncludeOnly,
        )

        return {
            "oneOf": [
                AWSNamespaceFiltersExcludeOnly,
                AWSNamespaceFiltersIncludeOnly,
            ],
        }
