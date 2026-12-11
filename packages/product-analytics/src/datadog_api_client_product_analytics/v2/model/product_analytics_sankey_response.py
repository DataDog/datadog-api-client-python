# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_response_data import (
        ProductAnalyticsSankeyResponseData,
    )
    from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_response_meta import (
        ProductAnalyticsSankeyResponseMeta,
    )


class ProductAnalyticsSankeyResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_response_data import (
            ProductAnalyticsSankeyResponseData,
        )
        from datadog_api_client_product_analytics.v2.model.product_analytics_sankey_response_meta import (
            ProductAnalyticsSankeyResponseMeta,
        )

        return {
            "data": (ProductAnalyticsSankeyResponseData,),
            "meta": (ProductAnalyticsSankeyResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_,
        data: ProductAnalyticsSankeyResponseData,
        meta: Union[ProductAnalyticsSankeyResponseMeta, UnsetType] = unset,
        **kwargs,
    ):
        """
        Response for a Sankey diagram query.

        :param data: The single JSON:API resource holding a computed Sankey diagram. Its attributes contain the
            nodes of every column and the links that carry sessions between them.
        :type data: ProductAnalyticsSankeyResponseData

        :param meta: Metadata for a Sankey diagram response.
        :type meta: ProductAnalyticsSankeyResponseMeta, optional
        """
        if meta is not unset:
            kwargs["meta"] = meta
        super().__init__(kwargs)

        self_.data = data
