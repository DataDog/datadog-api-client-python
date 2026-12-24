# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.apm_stats_query import ApmStatsQuery
    from datadog_api_client.v1_20270101.model.request_style import RequestStyle


class DistributionBackendRequestApmStatsQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.apm_stats_query import ApmStatsQuery
        from datadog_api_client.v1_20270101.model.request_style import RequestStyle

        return {
            "apm_stats_query": (ApmStatsQuery,),
            "style": (RequestStyle,),
        }

    attribute_map = {
        "apm_stats_query": "apm_stats_query",
        "style": "style",
    }

    def __init__(self_, apm_stats_query: ApmStatsQuery, style: Union[RequestStyle, UnsetType] = unset, **kwargs):
        """
        Distribution Backend Request Apm Stats Query.

        :param apm_stats_query: Apm Stats Query.
        :type apm_stats_query: ApmStatsQuery

        :param style: Request Style.
        :type style: RequestStyle, optional
        """
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.apm_stats_query = apm_stats_query
