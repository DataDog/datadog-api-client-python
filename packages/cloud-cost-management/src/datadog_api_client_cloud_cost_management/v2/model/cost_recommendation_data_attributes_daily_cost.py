# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class CostRecommendationDataAttributesDailyCost(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "amount": (float,),
            "currency": (str,),
        }

    attribute_map = {
        "amount": "amount",
        "currency": "currency",
    }

    def __init__(self_, amount: float, currency: str, **kwargs):
        """
        Current daily cost of the resource, the same amount as the ``@daily_cost`` attribute. Multiply by 30
        for a monthly amount or by 365 for a yearly amount.

        :param amount: Numeric amount of the daily cost.
        :type amount: float

        :param currency: ISO 4217 currency code for the amount, the organization's Cloud Cost Management display currency
            (the ``@daily_cost_currency`` attribute).
        :type currency: str
        """
        super().__init__(kwargs)

        self_.amount = amount
        self_.currency = currency
