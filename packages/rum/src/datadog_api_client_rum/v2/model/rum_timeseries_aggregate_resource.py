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
    from datadog_api_client_rum.v2.model.rum_timeseries_aggregate_attributes import RUMTimeseriesAggregateAttributes
    from datadog_api_client_rum.v2.model.rum_timeseries_aggregate_type import RUMTimeseriesAggregateType


class RUMTimeseriesAggregateResource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_timeseries_aggregate_attributes import RUMTimeseriesAggregateAttributes
        from datadog_api_client_rum.v2.model.rum_timeseries_aggregate_type import RUMTimeseriesAggregateType

        return {
            "attributes": (RUMTimeseriesAggregateAttributes,),
            "id": (str,),
            "type": (RUMTimeseriesAggregateType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: RUMTimeseriesAggregateAttributes, id: str, type: RUMTimeseriesAggregateType, **kwargs
    ):
        """
        JSON:API resource for the query result.

        :param attributes: Aggregations for the requested session timeseries.
        :type attributes: RUMTimeseriesAggregateAttributes

        :param id: Deterministic identifier for the request parameters.
        :type id: str

        :param type: JSON:API resource type for RUM session timeseries aggregations.
        :type type: RUMTimeseriesAggregateType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
