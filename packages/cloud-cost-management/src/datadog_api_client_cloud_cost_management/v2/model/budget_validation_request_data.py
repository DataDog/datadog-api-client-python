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
    from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes import (
        BudgetWithEntriesDataAttributes,
    )
    from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_type import (
        BudgetWithEntriesDataType,
    )


class BudgetValidationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_attributes import (
            BudgetWithEntriesDataAttributes,
        )
        from datadog_api_client_cloud_cost_management.v2.model.budget_with_entries_data_type import (
            BudgetWithEntriesDataType,
        )

        return {
            "attributes": (BudgetWithEntriesDataAttributes,),
            "id": (str,),
            "type": (BudgetWithEntriesDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: BudgetWithEntriesDataType,
        attributes: Union[BudgetWithEntriesDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The data object for a budget validation request, containing the resource type, ID, and budget attributes to validate.

        :param attributes: The attributes of a budget including all its monthly entries.
        :type attributes: BudgetWithEntriesDataAttributes, optional

        :param id: The unique identifier of the budget to validate.
        :type id: str, optional

        :param type: Budget resource type.
        :type type: BudgetWithEntriesDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
