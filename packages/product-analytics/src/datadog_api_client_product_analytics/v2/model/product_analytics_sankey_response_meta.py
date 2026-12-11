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
    from datadog_api_client_product_analytics.v2.model.product_analytics_response_meta_status import (
        ProductAnalyticsResponseMetaStatus,
    )


class ProductAnalyticsSankeyResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_product_analytics.v2.model.product_analytics_response_meta_status import (
            ProductAnalyticsResponseMetaStatus,
        )

        return {
            "auto_sampled": (bool,),
            "request_id": (str,),
            "status": (ProductAnalyticsResponseMetaStatus,),
        }

    attribute_map = {
        "auto_sampled": "auto_sampled",
        "request_id": "request_id",
        "status": "status",
    }

    def __init__(
        self_,
        auto_sampled: Union[bool, UnsetType] = unset,
        request_id: Union[str, UnsetType] = unset,
        status: Union[ProductAnalyticsResponseMetaStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        Metadata for a Sankey diagram response.

        :param auto_sampled: Present and ``true`` when the service sampled the sessions and scaled up the counts. Treat the counts as
            estimates when it is set.
        :type auto_sampled: bool, optional

        :param request_id: Unique identifier of the query.
        :type request_id: str, optional

        :param status: The execution status of a Product Analytics query.
        :type status: ProductAnalyticsResponseMetaStatus, optional
        """
        if auto_sampled is not unset:
            kwargs["auto_sampled"] = auto_sampled
        if request_id is not unset:
            kwargs["request_id"] = request_id
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
