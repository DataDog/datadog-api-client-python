# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.legacy_funnel_query import LegacyFunnelQuery
    from datadog_api_client.v1_20270101.model.legacy_funnel_request_request_type import LegacyFunnelRequestRequestType
    from datadog_api_client.v1_20270101.model.legacy_product_analytics_funnel_query import (
        LegacyProductAnalyticsFunnelQuery,
    )
    from datadog_api_client.v1_20270101.model.legacy_rum_funnel_query import LegacyRumFunnelQuery


class LegacyFunnelRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.legacy_funnel_query import LegacyFunnelQuery
        from datadog_api_client.v1_20270101.model.legacy_funnel_request_request_type import (
            LegacyFunnelRequestRequestType,
        )

        return {
            "query": (LegacyFunnelQuery,),
            "request_type": (LegacyFunnelRequestRequestType,),
        }

    attribute_map = {
        "query": "query",
        "request_type": "request_type",
    }

    def __init__(
        self_,
        query: Union[LegacyFunnelQuery, LegacyProductAnalyticsFunnelQuery, LegacyRumFunnelQuery],
        request_type: LegacyFunnelRequestRequestType,
        **kwargs,
    ):
        """
        The legacy funnel is still used by RUM Funnel users, but no further feature updates will be made to it.

        :param query: The legacy funnel is still used by RUM Funnel users, but no further feature updates will be made to it.
        :type query: LegacyFunnelQuery

        :param request_type: Request type discriminator.
        :type request_type: LegacyFunnelRequestRequestType
        """
        super().__init__(kwargs)

        self_.query = query
        self_.request_type = request_type
