# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class OIDCCloudAuthIntakeMappingType(ModelSimple):
    """
    Resource type for a Custom OIDC intake mapping.

    :param value: If omitted defaults to "custom_oidc_intake_mapping". Must be one of ["custom_oidc_intake_mapping"].
    :type value: str
    """

    allowed_values = {
        "custom_oidc_intake_mapping",
    }
    CUSTOM_OIDC_INTAKE_MAPPING: ClassVar["OIDCCloudAuthIntakeMappingType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


OIDCCloudAuthIntakeMappingType.CUSTOM_OIDC_INTAKE_MAPPING = OIDCCloudAuthIntakeMappingType("custom_oidc_intake_mapping")
