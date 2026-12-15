# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes_entries_items_costs import (
        BudgetWithEntriesDataAttributesEntriesItemsCosts,
    )
    from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes_entries_items_tag_filters_items import (
        BudgetWithEntriesDataAttributesEntriesItemsTagFiltersItems,
    )


class BudgetWithEntriesDataAttributesEntriesItems(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes_entries_items_costs import (
            BudgetWithEntriesDataAttributesEntriesItemsCosts,
        )
        from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes_entries_items_tag_filters_items import (
            BudgetWithEntriesDataAttributesEntriesItemsTagFiltersItems,
        )

        return {
            "amount": (float,),
            "costs": (BudgetWithEntriesDataAttributesEntriesItemsCosts,),
            "month": (int,),
            "tag_filters": ([BudgetWithEntriesDataAttributesEntriesItemsTagFiltersItems],),
        }

    attribute_map = {
        "amount": "amount",
        "costs": "costs",
        "month": "month",
        "tag_filters": "tag_filters",
    }

    def __init__(
        self_,
        amount: Union[float, UnsetType] = unset,
        costs: Union[BudgetWithEntriesDataAttributesEntriesItemsCosts, UnsetType] = unset,
        month: Union[int, UnsetType] = unset,
        tag_filters: Union[List[BudgetWithEntriesDataAttributesEntriesItemsTagFiltersItems], UnsetType] = unset,
        **kwargs,
    ):
        """
        A single monthly budget entry defining the allocated amount and optional tag filters for a specific month.

        :param amount: The budgeted amount for this entry.
        :type amount: float, optional

        :param costs: Cost data for a single budget entry.
        :type costs: BudgetWithEntriesDataAttributesEntriesItemsCosts, optional

        :param month: The month this budget entry applies to, in YYYYMM format.
        :type month: int, optional

        :param tag_filters: The list of tag filters that scope this budget entry to specific resources.
        :type tag_filters: [BudgetWithEntriesDataAttributesEntriesItemsTagFiltersItems], optional
        """
        if amount is not unset:
            kwargs["amount"] = amount
        if costs is not unset:
            kwargs["costs"] = costs
        if month is not unset:
            kwargs["month"] = month
        if tag_filters is not unset:
            kwargs["tag_filters"] = tag_filters
        super().__init__(kwargs)
