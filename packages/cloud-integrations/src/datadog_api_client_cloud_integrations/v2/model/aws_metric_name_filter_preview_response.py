# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filter_preview_response_data import (
        AWSMetricNameFilterPreviewResponseData,
    )


class AWSMetricNameFilterPreviewResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.aws_metric_name_filter_preview_response_data import (
            AWSMetricNameFilterPreviewResponseData,
        )

        return {
            "data": (AWSMetricNameFilterPreviewResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: AWSMetricNameFilterPreviewResponseData, **kwargs):
        """
        AWS metric name filter preview response body.

        :param data: AWS metric name filter preview response data.
        :type data: AWSMetricNameFilterPreviewResponseData
        """
        super().__init__(kwargs)

        self_.data = data
