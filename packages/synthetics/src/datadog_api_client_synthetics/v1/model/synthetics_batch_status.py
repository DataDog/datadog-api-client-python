# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SyntheticsBatchStatus(ModelSimple):
    """
    Status of a CI batch or an individual run. A batch status is `in_progress`,
        `passed`, or `failed`. An individual run status can also be `skipped`.

    :param value: Must be one of ["passed", "skipped", "failed", "in_progress"].
    :type value: str
    """

    allowed_values = {
        "passed",
        "skipped",
        "failed",
        "in_progress",
    }
    PASSED: ClassVar["SyntheticsBatchStatus"]
    SKIPPED: ClassVar["SyntheticsBatchStatus"]
    FAILED: ClassVar["SyntheticsBatchStatus"]
    IN_PROGRESS: ClassVar["SyntheticsBatchStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SyntheticsBatchStatus.PASSED = SyntheticsBatchStatus("passed")
SyntheticsBatchStatus.SKIPPED = SyntheticsBatchStatus("skipped")
SyntheticsBatchStatus.FAILED = SyntheticsBatchStatus("failed")
SyntheticsBatchStatus.IN_PROGRESS = SyntheticsBatchStatus("in_progress")
