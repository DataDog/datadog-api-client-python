# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_postmortem_create_attributes import IncidentPostmortemCreateAttributes
    from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType


class IncidentPostmortemCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_create_attributes import IncidentPostmortemCreateAttributes
        from datadog_api_client.v2.model.incident_postmortem_type import IncidentPostmortemType

        return {
            "attributes": (IncidentPostmortemCreateAttributes,),
            "type": (IncidentPostmortemType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: IncidentPostmortemCreateAttributes, type: IncidentPostmortemType, **kwargs):
        """
        Incident postmortem data for a create request.

        :param attributes: Attributes for creating an incident postmortem. Send ``title`` and ``document_url`` to link
            an existing document, or ``postmortem_template_id`` to generate one from a template.
        :type attributes: IncidentPostmortemCreateAttributes

        :param type: Incident postmortem resource type.
        :type type: IncidentPostmortemType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
