# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DeploymentGateFeedbackLegacyValue(ModelSimple):
    """
    Legacy feedback alias accepted when `verdict` is omitted.
        - `accurate`: Maps to `correct`.
        - `false_positive`: Maps to `incorrect`.

    :param value: Must be one of ["accurate", "false_positive"].
    :type value: str
    """

    allowed_values = {
        "accurate",
        "false_positive",
    }
    ACCURATE: ClassVar["DeploymentGateFeedbackLegacyValue"]
    FALSE_POSITIVE: ClassVar["DeploymentGateFeedbackLegacyValue"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DeploymentGateFeedbackLegacyValue.ACCURATE = DeploymentGateFeedbackLegacyValue("accurate")
DeploymentGateFeedbackLegacyValue.FALSE_POSITIVE = DeploymentGateFeedbackLegacyValue("false_positive")
