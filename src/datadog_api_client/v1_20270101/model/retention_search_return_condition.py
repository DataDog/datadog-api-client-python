# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RetentionSearchReturnCondition(ModelSimple):
    """
    Defines the condition for a successful return:
        - conversion_on: The entity returned exactly within the return period
        - conversion_on_or_after: The entity returned on or after the specified return period

    :param value: Must be one of ["conversion_on", "conversion_on_or_after"].
    :type value: str
    """

    allowed_values = {
        "conversion_on",
        "conversion_on_or_after",
    }
    CONVERSION_ON: ClassVar["RetentionSearchReturnCondition"]
    CONVERSION_ON_OR_AFTER: ClassVar["RetentionSearchReturnCondition"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RetentionSearchReturnCondition.CONVERSION_ON = RetentionSearchReturnCondition("conversion_on")
RetentionSearchReturnCondition.CONVERSION_ON_OR_AFTER = RetentionSearchReturnCondition("conversion_on_or_after")
