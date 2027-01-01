# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AugmentedQueryJoinConditionAugmentAttributeNormalization(ModelSimple):
    """
    Augmented Query Join Condition Augment Attribute Normalization.

    :param value: If omitted defaults to "metric_tag". Must be one of ["metric_tag"].
    :type value: str
    """

    allowed_values = {
        "metric_tag",
    }
    METRIC_TAG: ClassVar["AugmentedQueryJoinConditionAugmentAttributeNormalization"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AugmentedQueryJoinConditionAugmentAttributeNormalization.METRIC_TAG = (
    AugmentedQueryJoinConditionAugmentAttributeNormalization("metric_tag")
)
