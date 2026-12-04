# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus(ModelSimple):
    """
    The status of the component.

    :param value: Must be one of ["operational", "degraded", "partial_outage", "major_outage"].
    :type value: str
    """

    allowed_values = {
        "operational",
        "degraded",
        "partial_outage",
        "major_outage",
    }
    OPERATIONAL: ClassVar["PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus"]
    DEGRADED: ClassVar["PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus"]
    PARTIAL_OUTAGE: ClassVar["PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus"]
    MAJOR_OUTAGE: ClassVar["PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus.OPERATIONAL = (
    PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus("operational")
)
PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus.DEGRADED = (
    PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus("degraded")
)
PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus.PARTIAL_OUTAGE = (
    PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus("partial_outage")
)
PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus.MAJOR_OUTAGE = (
    PatchDegradationTemplateRequestDataAttributesComponentsAffectedItemsStatus("major_outage")
)
