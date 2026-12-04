# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class SyntheticsPatchTestOperationName(ModelSimple):
    """
    The operation to perform

    :param value: Must be one of ["add", "remove", "replace", "move", "copy", "test"].
    :type value: str
    """

    allowed_values = {
        "add",
        "remove",
        "replace",
        "move",
        "copy",
        "test",
    }
    ADD: ClassVar["SyntheticsPatchTestOperationName"]
    REMOVE: ClassVar["SyntheticsPatchTestOperationName"]
    REPLACE: ClassVar["SyntheticsPatchTestOperationName"]
    MOVE: ClassVar["SyntheticsPatchTestOperationName"]
    COPY: ClassVar["SyntheticsPatchTestOperationName"]
    TEST: ClassVar["SyntheticsPatchTestOperationName"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


SyntheticsPatchTestOperationName.ADD = SyntheticsPatchTestOperationName("add")
SyntheticsPatchTestOperationName.REMOVE = SyntheticsPatchTestOperationName("remove")
SyntheticsPatchTestOperationName.REPLACE = SyntheticsPatchTestOperationName("replace")
SyntheticsPatchTestOperationName.MOVE = SyntheticsPatchTestOperationName("move")
SyntheticsPatchTestOperationName.COPY = SyntheticsPatchTestOperationName("copy")
SyntheticsPatchTestOperationName.TEST = SyntheticsPatchTestOperationName("test")
