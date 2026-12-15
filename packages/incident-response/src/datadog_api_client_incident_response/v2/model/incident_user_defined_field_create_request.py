# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.incident_user_defined_field_create_data import (
        IncidentUserDefinedFieldCreateData,
    )


class IncidentUserDefinedFieldCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_user_defined_field_create_data import (
            IncidentUserDefinedFieldCreateData,
        )

        return {
            "data": (IncidentUserDefinedFieldCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IncidentUserDefinedFieldCreateData, **kwargs):
        """
        Request body for creating an incident user-defined field.

        :param data: Data for creating an incident user-defined field.
        :type data: IncidentUserDefinedFieldCreateData
        """
        super().__init__(kwargs)

        self_.data = data
