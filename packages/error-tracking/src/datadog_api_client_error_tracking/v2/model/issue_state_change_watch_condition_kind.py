# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IssueStateChangeWatchConditionKind(ModelSimple):
    """
    Kind of the watch condition that was met.

    :param value: Must be one of ["OCCURRENCES", "CARDINALITY", "ELAPSED_TIME"].
    :type value: str
    """

    allowed_values = {
        "OCCURRENCES",
        "CARDINALITY",
        "ELAPSED_TIME",
    }
    OCCURRENCES: ClassVar["IssueStateChangeWatchConditionKind"]
    CARDINALITY: ClassVar["IssueStateChangeWatchConditionKind"]
    ELAPSED_TIME: ClassVar["IssueStateChangeWatchConditionKind"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IssueStateChangeWatchConditionKind.OCCURRENCES = IssueStateChangeWatchConditionKind("OCCURRENCES")
IssueStateChangeWatchConditionKind.CARDINALITY = IssueStateChangeWatchConditionKind("CARDINALITY")
IssueStateChangeWatchConditionKind.ELAPSED_TIME = IssueStateChangeWatchConditionKind("ELAPSED_TIME")
