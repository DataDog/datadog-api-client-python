# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.commitments_azure_pre_purchase_plan_status import (
        CommitmentsAzurePrePurchasePlanStatus,
    )


class CommitmentsAzurePrePurchasePlanCommitment(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.commitments_azure_pre_purchase_plan_status import (
            CommitmentsAzurePrePurchasePlanStatus,
        )

        return {
            "commitment_id": (str,),
            "cost": (float, none_type),
            "discount": (float, none_type),
            "expiration_date": (str,),
            "name": (str,),
            "purchased_units": (float, none_type),
            "realized_savings_in_period": (float, none_type),
            "remaining": (float, none_type),
            "remaining_percent": (float, none_type),
            "start_date": (str,),
            "status": (CommitmentsAzurePrePurchasePlanStatus,),
            "term_length_months": (int,),
            "type": (str,),
            "unit_label": (str, none_type),
            "used": (float, none_type),
            "used_in_period": (float, none_type),
            "wasted": (float, none_type),
        }

    attribute_map = {
        "commitment_id": "commitment_id",
        "cost": "cost",
        "discount": "discount",
        "expiration_date": "expiration_date",
        "name": "name",
        "purchased_units": "purchased_units",
        "realized_savings_in_period": "realized_savings_in_period",
        "remaining": "remaining",
        "remaining_percent": "remaining_percent",
        "start_date": "start_date",
        "status": "status",
        "term_length_months": "term_length_months",
        "type": "type",
        "unit_label": "unit_label",
        "used": "used",
        "used_in_period": "used_in_period",
        "wasted": "wasted",
    }

    def __init__(
        self_,
        commitment_id: str,
        cost: Union[float, none_type],
        discount: Union[float, none_type],
        name: str,
        purchased_units: Union[float, none_type],
        realized_savings_in_period: Union[float, none_type],
        remaining: Union[float, none_type],
        remaining_percent: Union[float, none_type],
        status: Union[CommitmentsAzurePrePurchasePlanStatus, none_type],
        type: str,
        unit_label: Union[str, none_type],
        used: Union[float, none_type],
        used_in_period: Union[float, none_type],
        wasted: Union[float, none_type],
        expiration_date: Union[str, UnsetType] = unset,
        start_date: Union[str, UnsetType] = unset,
        term_length_months: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Azure pre-purchase plan details. Costs are in the unit given by ``meta.cost_unit``.

        :param commitment_id: The product order ID of the plan.
        :type commitment_id: str

        :param cost: The purchase cost of the plan. ``null`` when unknown.
        :type cost: float, none_type

        :param discount: The discount on the list value of the purchased units, from 0 to 100. ``null`` when it cannot be derived.
        :type discount: float, none_type

        :param expiration_date: The last day of the plan. Omitted when unknown.
        :type expiration_date: str, optional

        :param name: The display name of the plan.
        :type name: str

        :param purchased_units: The number of units purchased. ``null`` when unknown.
        :type purchased_units: float, none_type

        :param realized_savings_in_period: The savings realized during the requested time range. ``null`` when unknown.
        :type realized_savings_in_period: float, none_type

        :param remaining: The cost left to use at the end of the requested time range. ``null`` when unknown.
        :type remaining: float, none_type

        :param remaining_percent: The percentage of the cost left to use, from 0 to 100. ``null`` when unknown.
        :type remaining_percent: float, none_type

        :param start_date: The start date of the plan. Omitted when unknown.
        :type start_date: str, optional

        :param status: Status of an Azure pre-purchase plan. ``null`` when the expiration date is unknown.
        :type status: CommitmentsAzurePrePurchasePlanStatus, none_type

        :param term_length_months: The plan term in whole months. Omitted when the term is unknown.
        :type term_length_months: int, optional

        :param type: The Azure meter category of the plan.
        :type type: str

        :param unit_label: The label of the purchased units. ``null`` when unknown.
        :type unit_label: str, none_type

        :param used: The cost used from the purchase to the end of the requested time range. ``null`` when unknown.
        :type used: float, none_type

        :param used_in_period: The cost used during the requested time range. ``null`` when unknown.
        :type used_in_period: float, none_type

        :param wasted: The cost an expired plan left unused. ``0`` for an active plan, and ``null`` when unknown.
        :type wasted: float, none_type
        """
        if expiration_date is not unset:
            kwargs["expiration_date"] = expiration_date
        if start_date is not unset:
            kwargs["start_date"] = start_date
        if term_length_months is not unset:
            kwargs["term_length_months"] = term_length_months
        super().__init__(kwargs)

        self_.commitment_id = commitment_id
        self_.cost = cost
        self_.discount = discount
        self_.name = name
        self_.purchased_units = purchased_units
        self_.realized_savings_in_period = realized_savings_in_period
        self_.remaining = remaining
        self_.remaining_percent = remaining_percent
        self_.status = status
        self_.type = type
        self_.unit_label = unit_label
        self_.used = used
        self_.used_in_period = used_in_period
        self_.wasted = wasted
