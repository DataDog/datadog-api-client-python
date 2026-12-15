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
    from datadog_api_client_metrics.v2.model.historical_metrics_configuration_type import (
        HistoricalMetricsConfigurationType,
    )


class HistoricalMetricsConfigurationCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_metrics.v2.model.historical_metrics_configuration_type import (
            HistoricalMetricsConfigurationType,
        )

        return {
            "id": (str,),
            "type": (HistoricalMetricsConfigurationType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: HistoricalMetricsConfigurationType, **kwargs):
        """
        Data object for enabling historical metrics ingestion for a metric.

        :param id: The metric name, used as the resource ID.
        :type id: str

        :param type: The historical metrics configuration resource type.
        :type type: HistoricalMetricsConfigurationType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
