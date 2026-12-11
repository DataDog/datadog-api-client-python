# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CreateStatusPageRequestDataAttributesType(ModelSimple):
    """
    The type of the status page controlling how the status page is accessed. Public pages are accessible to anyone, internal pages are accessible to authenticated users in the Datadog organization, and private pages are accessible only to users matching an allow email access policy and no deny email access policy.

    :param value: Must be one of ["public", "internal", "private"].
    :type value: str
    """

    allowed_values = {
        "public",
        "internal",
        "private",
    }
    PUBLIC: ClassVar["CreateStatusPageRequestDataAttributesType"]
    INTERNAL: ClassVar["CreateStatusPageRequestDataAttributesType"]
    PRIVATE: ClassVar["CreateStatusPageRequestDataAttributesType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CreateStatusPageRequestDataAttributesType.PUBLIC = CreateStatusPageRequestDataAttributesType("public")
CreateStatusPageRequestDataAttributesType.INTERNAL = CreateStatusPageRequestDataAttributesType("internal")
CreateStatusPageRequestDataAttributesType.PRIVATE = CreateStatusPageRequestDataAttributesType("private")
