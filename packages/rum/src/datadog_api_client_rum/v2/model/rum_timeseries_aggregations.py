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
    pass


class RUMTimeseriesAggregations(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        from datadog_api_client_rum.v2.model.rum_timeseries_aggregation_values import RUMTimeseriesAggregationValues

        return (RUMTimeseriesAggregationValues,)

    def __init__(self_, **kwargs):
        """
        Aggregation results keyed by value column name.
        """
        super().__init__(kwargs)
