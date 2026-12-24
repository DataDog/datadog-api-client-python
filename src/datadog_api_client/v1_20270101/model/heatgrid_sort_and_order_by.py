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
    from datadog_api_client.v1_20270101.model.heatgrid_sort_and_order_by_nesting_display import (
        HeatgridSortAndOrderByNestingDisplay,
    )
    from datadog_api_client.v1_20270101.model.flat_sort_by import FlatSortBy
    from datadog_api_client.v1_20270101.model.flat_sort_by_value import FlatSortByValue
    from datadog_api_client.v1_20270101.model.flat_sort_by_label import FlatSortByLabel


class HeatgridSortAndOrderBy(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.heatgrid_sort_and_order_by_nesting_display import (
            HeatgridSortAndOrderByNestingDisplay,
        )
        from datadog_api_client.v1_20270101.model.flat_sort_by import FlatSortBy

        return {
            "nesting_display": (HeatgridSortAndOrderByNestingDisplay,),
            "sort_by": (FlatSortBy,),
        }

    attribute_map = {
        "nesting_display": "nesting_display",
        "sort_by": "sort_by",
    }

    def __init__(
        self_,
        nesting_display: HeatgridSortAndOrderByNestingDisplay,
        sort_by: Union[FlatSortBy, FlatSortByValue, FlatSortByLabel],
        **kwargs,
    ):
        """
        Heatgrid Sort And Order By.

        :param nesting_display: Heatgrid Sort And Order By Nesting Display.
        :type nesting_display: HeatgridSortAndOrderByNestingDisplay

        :param sort_by: Sort spec for the "flat" heatgrid nesting display.

            Flat mode means every series — regardless of which query or group-by
            produced it — is treated as a separate row. Sort is therefore defined by
            a single property:

            * ``value`` : reduce each series' timeseries values to a scalar using
              ``aggregation`` , then sort by that scalar.
            * ``label`` : sort alphabetically by the series' display label.
        :type sort_by: FlatSortBy
        """
        super().__init__(kwargs)

        self_.nesting_display = nesting_display
        self_.sort_by = sort_by
