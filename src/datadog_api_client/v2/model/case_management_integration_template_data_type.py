# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CaseManagementIntegrationTemplateDataType(ModelSimple):
    """
    Integration templates resource type.

    :param value: If omitted defaults to "integration_templates". Must be one of ["integration_templates"].
    :type value: str
    """

    allowed_values = {
        "integration_templates",
    }
    INTEGRATION_TEMPLATES: ClassVar["CaseManagementIntegrationTemplateDataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CaseManagementIntegrationTemplateDataType.INTEGRATION_TEMPLATES = CaseManagementIntegrationTemplateDataType(
    "integration_templates"
)
