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
    from datadog_api_client.v1_20270101.model.product_analytics_cohort_query_data_source import (
        ProductAnalyticsCohortQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.display_mode import DisplayMode
    from datadog_api_client.v1_20270101.model.cohort_window_size import CohortWindowSize


class ProductAnalyticsCohortQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.product_analytics_cohort_query_data_source import (
            ProductAnalyticsCohortQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.display_mode import DisplayMode
        from datadog_api_client.v1_20270101.model.cohort_window_size import CohortWindowSize

        return {
            "data_source": (ProductAnalyticsCohortQueryDataSource,),
            "display_mode": (DisplayMode,),
            "inclusion_search": (str,),
            "return_search": (str,),
            "segment_id": (str,),
            "window_size": (CohortWindowSize,),
        }

    attribute_map = {
        "data_source": "data_source",
        "display_mode": "display_mode",
        "inclusion_search": "inclusion_search",
        "return_search": "return_search",
        "segment_id": "segment_id",
        "window_size": "window_size",
    }

    def __init__(
        self_,
        data_source: ProductAnalyticsCohortQueryDataSource,
        display_mode: DisplayMode,
        inclusion_search: str,
        return_search: str,
        window_size: CohortWindowSize,
        segment_id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Product Analytics Cohort Query.

        :param data_source: Data source for the query.
        :type data_source: ProductAnalyticsCohortQueryDataSource

        :param display_mode: Determine which numeric value to display
            Absolute: the raw count of sessions as an integer
            Percentage: The fraction of sessions relative to the first window in a cohort
        :type display_mode: DisplayMode

        :param inclusion_search: Inclusion search.
        :type inclusion_search: str

        :param return_search: Return search.
        :type return_search: str

        :param segment_id: Segment id.
        :type segment_id: str, optional

        :param window_size: Alignment behavior by window type:

            * month is calendar aligned (months are not uniformly sized due to leap years, February, etc)
            * week is calendar aligned (starts on Monday), rather than using the same weekday as today
            * days are calculated relative to midnight
        :type window_size: CohortWindowSize
        """
        if segment_id is not unset:
            kwargs["segment_id"] = segment_id
        super().__init__(kwargs)

        self_.data_source = data_source
        self_.display_mode = display_mode
        self_.inclusion_search = inclusion_search
        self_.return_search = return_search
        self_.window_size = window_size
