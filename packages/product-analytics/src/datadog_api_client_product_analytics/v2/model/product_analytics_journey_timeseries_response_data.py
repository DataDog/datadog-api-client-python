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
    from datadog_api_client_product_analytics.v2.model.product_analytics_timeseries_response_attributes import (
        ProductAnalyticsTimeseriesResponseAttributes,
    )
    from datadog_api_client_product_analytics.v2.model.product_analytics_journey_timeseries_response_type import (
        ProductAnalyticsJourneyTimeseriesResponseType,
    )


class ProductAnalyticsJourneyTimeseriesResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_timeseries_response_attributes import (
            ProductAnalyticsTimeseriesResponseAttributes,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_journey_timeseries_response_type import (
            ProductAnalyticsJourneyTimeseriesResponseType,
        )

        return {
            "attributes": (ProductAnalyticsTimeseriesResponseAttributes,),
            "id": (str,),
            "type": (ProductAnalyticsJourneyTimeseriesResponseType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ProductAnalyticsTimeseriesResponseAttributes,
        id: str,
        type: ProductAnalyticsJourneyTimeseriesResponseType,
        **kwargs,
    ):
        """
        The single JSON:API resource holding journey timeseries results. Its attributes contain one
        series per group along with the timestamps the points fall on.

        :param attributes: Attributes of a timeseries analytics response, containing series data, timestamps, and
            interval definitions.
        :type attributes: ProductAnalyticsTimeseriesResponseAttributes

        :param id: Identifier of this result.
        :type id: str

        :param type: The resource type identifier for a journey timeseries response.
        :type type: ProductAnalyticsJourneyTimeseriesResponseType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
