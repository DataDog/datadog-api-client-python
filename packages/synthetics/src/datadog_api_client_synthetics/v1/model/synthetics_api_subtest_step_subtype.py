# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SyntheticsAPISubtestStepSubtype(ModelSimple):
    """
    The subtype of the Synthetic multi-step API subtest step.

    :param value: If omitted defaults to "playSubTest". Must be one of ["playSubTest"].
    :type value: str
    """

    allowed_values = {
        "playSubTest",
    }
    PLAY_SUB_TEST: ClassVar["SyntheticsAPISubtestStepSubtype"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SyntheticsAPISubtestStepSubtype.PLAY_SUB_TEST = SyntheticsAPISubtestStepSubtype("playSubTest")
