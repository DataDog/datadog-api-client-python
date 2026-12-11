# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class WorkflowRunAsInitiatorType(ModelSimple):
    """
    The initiator run-as type.

    :param value: If omitted defaults to "initiator". Must be one of ["initiator"].
    :type value: str
    """

    allowed_values = {
        "initiator",
    }
    INITIATOR: ClassVar["WorkflowRunAsInitiatorType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


WorkflowRunAsInitiatorType.INITIATOR = WorkflowRunAsInitiatorType("initiator")
