# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class BetweenModeQueryDataSource(ModelSimple):
    """
    Data source for the query.

    :param value: Must be one of ["product_analytics_journey", "rum_journey"].
    :type value: str
    """

    allowed_values = {
        "product_analytics_journey",
        "rum_journey",
    }
    PRODUCT_ANALYTICS_JOURNEY: ClassVar["BetweenModeQueryDataSource"]
    RUM_JOURNEY: ClassVar["BetweenModeQueryDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


BetweenModeQueryDataSource.PRODUCT_ANALYTICS_JOURNEY = BetweenModeQueryDataSource("product_analytics_journey")
BetweenModeQueryDataSource.RUM_JOURNEY = BetweenModeQueryDataSource("rum_journey")
