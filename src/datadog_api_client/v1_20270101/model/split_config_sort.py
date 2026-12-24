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
    from datadog_api_client.v1_20270101.model.split_sort_compute import SplitSortCompute
    from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder


class SplitConfigSort(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.split_sort_compute import SplitSortCompute
        from datadog_api_client.v1_20270101.model.query_sort_order import QuerySortOrder

        return {
            "compute": (SplitSortCompute,),
            "order": (QuerySortOrder,),
        }

    attribute_map = {
        "compute": "compute",
        "order": "order",
    }

    def __init__(self_, order: QuerySortOrder, compute: Union[SplitSortCompute, UnsetType] = unset, **kwargs):
        """
        Sorting configuration for the results.

        :param compute: Split Sort Compute.
        :type compute: SplitSortCompute, optional

        :param order: Query Sort Order.
        :type order: QuerySortOrder
        """
        if compute is not unset:
            kwargs["compute"] = compute
        super().__init__(kwargs)

        self_.order = order
