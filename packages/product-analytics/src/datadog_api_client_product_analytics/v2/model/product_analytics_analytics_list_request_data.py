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
    from datadog_api_client_product_analytics.v2.model.product_analytics_analytics_list_request_attributes import (
        ProductAnalyticsAnalyticsListRequestAttributes,
    )
    from datadog_api_client_product_analytics.v2.model.product_analytics_analytics_list_request_type import (
        ProductAnalyticsAnalyticsListRequestType,
    )


class ProductAnalyticsAnalyticsListRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_analytics_list_request_attributes import (
            ProductAnalyticsAnalyticsListRequestAttributes,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_analytics_list_request_type import (
            ProductAnalyticsAnalyticsListRequestType,
        )

        return {
            "attributes": (ProductAnalyticsAnalyticsListRequestAttributes,),
            "type": (ProductAnalyticsAnalyticsListRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ProductAnalyticsAnalyticsListRequestAttributes,
        type: ProductAnalyticsAnalyticsListRequestType,
        **kwargs,
    ):
        """
        Data object for an analytics list request.

        :param attributes: Attributes for an analytics list request.
        :type attributes: ProductAnalyticsAnalyticsListRequestAttributes

        :param type: The resource type for analytics list requests.
        :type type: ProductAnalyticsAnalyticsListRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
