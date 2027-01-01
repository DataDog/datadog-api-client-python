# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.legacy_rum_funnel_query_data_source import LegacyRumFunnelQueryDataSource
    from datadog_api_client.v1_20270101.model.rum_funnel_step import RumFunnelStep


class LegacyRumFunnelQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.legacy_rum_funnel_query_data_source import (
            LegacyRumFunnelQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.rum_funnel_step import RumFunnelStep

        return {
            "data_source": (LegacyRumFunnelQueryDataSource,),
            "query_string": (str,),
            "steps": ([RumFunnelStep],),
        }

    attribute_map = {
        "data_source": "data_source",
        "query_string": "query_string",
        "steps": "steps",
    }

    def __init__(
        self_, data_source: LegacyRumFunnelQueryDataSource, query_string: str, steps: List[RumFunnelStep], **kwargs
    ):
        """
        The legacy funnel is still used by RUM Funnel users, but no further feature updates will be made to it.

        :param data_source: Data source for the query.
        :type data_source: LegacyRumFunnelQueryDataSource

        :param query_string: Query string used to filter results.
        :type query_string: str

        :param steps: Steps.
        :type steps: [RumFunnelStep]
        """
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.query_string = query_string
        self_.steps = steps
