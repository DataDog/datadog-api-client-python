# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class FlatSortBy(ModelComposed):
    def __init__(self, **kwargs):
        """
        Sort spec for the "flat" heatgrid nesting display.

        Flat mode means every series — regardless of which query or group-by
        produced it — is treated as a separate row. Sort is therefore defined by
        a single property:

        * ``value`` : reduce each series' timeseries values to a scalar using
          ``aggregation`` , then sort by that scalar.
        * ``label`` : sort alphabetically by the series' display label.

        :param aggregation: Heat Grid Sort Aggregation.
        :type aggregation: HeatGridSortAggregation

        :param order: Query Sort Order.
        :type order: QuerySortOrder

        :param _property: Flat Sort By Value Property.
        :type _property: FlatSortByValueProperty
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.flat_sort_by_value import FlatSortByValue
        from datadog_api_client.v1_20270101.model.flat_sort_by_label import FlatSortByLabel

        return {
            "oneOf": [
                FlatSortByValue,
                FlatSortByLabel,
            ],
        }
