# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class BackendRetentionGridQueryDataSource(ModelSimple):
    """
    Data source for the query.

    :param value: If omitted defaults to "product_analytics_retention". Must be one of ["product_analytics_retention"].
    :type value: str
    """

    allowed_values = {
        "product_analytics_retention",
    }
    PRODUCT_ANALYTICS_RETENTION: ClassVar["BackendRetentionGridQueryDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


BackendRetentionGridQueryDataSource.PRODUCT_ANALYTICS_RETENTION = BackendRetentionGridQueryDataSource(
    "product_analytics_retention"
)
