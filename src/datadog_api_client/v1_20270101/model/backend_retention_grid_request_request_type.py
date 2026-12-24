# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class BackendRetentionGridRequestRequestType(ModelSimple):
    """
    Request type discriminator.

    :param value: If omitted defaults to "retention_grid". Must be one of ["retention_grid"].
    :type value: str
    """

    allowed_values = {
        "retention_grid",
    }
    RETENTION_GRID: ClassVar["BackendRetentionGridRequestRequestType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


BackendRetentionGridRequestRequestType.RETENTION_GRID = BackendRetentionGridRequestRequestType("retention_grid")
