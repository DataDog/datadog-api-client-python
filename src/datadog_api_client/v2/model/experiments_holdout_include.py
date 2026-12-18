# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutInclude(ModelSimple):
    """
    Related configuration to include in the holdout response.

    :param value: If omitted defaults to "configuration". Must be one of ["configuration"].
    :type value: str
    """

    allowed_values = {
        "configuration",
    }
    CONFIGURATION: ClassVar["ExperimentsHoldoutInclude"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutInclude.CONFIGURATION = ExperimentsHoldoutInclude("configuration")
