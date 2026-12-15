# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class AlertEventCustomAttributesLinksItemsCategory(ModelSimple):
    """
    The category of the link.

    :param value: Must be one of ["runbook", "documentation", "dashboard", "resource"].
    :type value: str
    """

    allowed_values = {
        "runbook",
        "documentation",
        "dashboard",
        "resource",
    }
    RUNBOOK: ClassVar["AlertEventCustomAttributesLinksItemsCategory"]
    DOCUMENTATION: ClassVar["AlertEventCustomAttributesLinksItemsCategory"]
    DASHBOARD: ClassVar["AlertEventCustomAttributesLinksItemsCategory"]
    RESOURCE: ClassVar["AlertEventCustomAttributesLinksItemsCategory"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


AlertEventCustomAttributesLinksItemsCategory.RUNBOOK = AlertEventCustomAttributesLinksItemsCategory("runbook")
AlertEventCustomAttributesLinksItemsCategory.DOCUMENTATION = AlertEventCustomAttributesLinksItemsCategory(
    "documentation"
)
AlertEventCustomAttributesLinksItemsCategory.DASHBOARD = AlertEventCustomAttributesLinksItemsCategory("dashboard")
AlertEventCustomAttributesLinksItemsCategory.RESOURCE = AlertEventCustomAttributesLinksItemsCategory("resource")
