# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RUMRetentionFilterRecommendationSource(ModelSimple):
    """
    Whether the recommendation is static or based on the application's RUM data.

    :param value: Must be one of ["static", "dynamic"].
    :type value: str
    """

    allowed_values = {
        "static",
        "dynamic",
    }
    STATIC: ClassVar["RUMRetentionFilterRecommendationSource"]
    DYNAMIC: ClassVar["RUMRetentionFilterRecommendationSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RUMRetentionFilterRecommendationSource.STATIC = RUMRetentionFilterRecommendationSource("static")
RUMRetentionFilterRecommendationSource.DYNAMIC = RUMRetentionFilterRecommendationSource("dynamic")
