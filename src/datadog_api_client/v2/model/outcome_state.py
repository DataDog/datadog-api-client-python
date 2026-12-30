# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class OutcomeState(ModelSimple):
    """
    The state of an outcome. `n/a` means the rule has no data for the entity; it cannot be written.

    :param value: Must be one of ["pass", "fail", "skip", "n/a"].
    :type value: str
    """

    allowed_values = {
        "pass",
        "fail",
        "skip",
        "n/a",
    }
    PASS: ClassVar["OutcomeState"]
    FAIL: ClassVar["OutcomeState"]
    SKIP: ClassVar["OutcomeState"]
    NOT_APPLICABLE: ClassVar["OutcomeState"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


OutcomeState.PASS = OutcomeState("pass")
OutcomeState.FAIL = OutcomeState("fail")
OutcomeState.SKIP = OutcomeState("skip")
OutcomeState.NOT_APPLICABLE = OutcomeState("n/a")
