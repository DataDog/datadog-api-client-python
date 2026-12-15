# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CustomCostsFileUpdateType(ModelSimple):
    """
    Type of the Custom Costs file resource.

    :param value: If omitted defaults to "cost_metadata". Must be one of ["cost_metadata"].
    :type value: str
    """

    allowed_values = {
        "cost_metadata",
    }
    COST_METADATA: ClassVar["CustomCostsFileUpdateType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CustomCostsFileUpdateType.COST_METADATA = CustomCostsFileUpdateType("cost_metadata")
