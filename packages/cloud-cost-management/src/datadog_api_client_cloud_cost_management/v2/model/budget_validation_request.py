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
    from datadog_api_client_cloud_cost_management.v2.model.budget_validation_request_data import (
        BudgetValidationRequestData,
    )


class BudgetValidationRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.budget_validation_request_data import (
            BudgetValidationRequestData,
        )

        return {
            "data": (BudgetValidationRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[BudgetValidationRequestData, UnsetType] = unset, **kwargs):
        """
        The request object for validating a budget configuration before creating or updating it.

        :param data: The data object for a budget validation request, containing the resource type, ID, and budget attributes to validate.
        :type data: BudgetValidationRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
