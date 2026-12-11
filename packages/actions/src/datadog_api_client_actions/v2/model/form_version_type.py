# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FormVersionType(ModelSimple):
    """
    The resource type for a form version.

    :param value: If omitted defaults to "form_versions". Must be one of ["form_versions"].
    :type value: str
    """

    allowed_values = {
        "form_versions",
    }
    FORM_VERSIONS: ClassVar["FormVersionType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FormVersionType.FORM_VERSIONS = FormVersionType("form_versions")
