# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ProductAnalyticsEventDataSource(ModelSimple):
    """
    Data source for Product Analytics event queries.

    :param value: If omitted defaults to "product_analytics". Must be one of ["product_analytics"].
    :type value: str
    """

    allowed_values = {
        "product_analytics",
    }
    PRODUCT_ANALYTICS: ClassVar["ProductAnalyticsEventDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ProductAnalyticsEventDataSource.PRODUCT_ANALYTICS = ProductAnalyticsEventDataSource("product_analytics")
