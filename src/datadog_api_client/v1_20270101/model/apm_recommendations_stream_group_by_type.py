# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ApmRecommendationsStreamGroupByType(ModelSimple):
    """
    Type discriminator.

    :param value: If omitted defaults to "custom_service_tag". Must be one of ["custom_service_tag"].
    :type value: str
    """

    allowed_values = {
        "custom_service_tag",
    }
    CUSTOM_SERVICE_TAG: ClassVar["ApmRecommendationsStreamGroupByType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ApmRecommendationsStreamGroupByType.CUSTOM_SERVICE_TAG = ApmRecommendationsStreamGroupByType("custom_service_tag")
