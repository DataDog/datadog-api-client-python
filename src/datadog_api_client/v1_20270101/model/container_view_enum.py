# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ContainerViewEnum(ModelSimple):
    """
    Container View Enum.

    :param value: Must be one of ["process", "container"].
    :type value: str
    """

    allowed_values = {
        "process",
        "container",
    }
    PROCESS: ClassVar["ContainerViewEnum"]
    CONTAINER: ClassVar["ContainerViewEnum"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ContainerViewEnum.PROCESS = ContainerViewEnum("process")
ContainerViewEnum.CONTAINER = ContainerViewEnum("container")
