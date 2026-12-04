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
    from datadog_api_client_incident_response.v2.model.incident_rule_data_response import IncidentRuleDataResponse


class IncidentRuleResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.incident_rule_data_response import IncidentRuleDataResponse

        return {
            "data": (IncidentRuleDataResponse,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IncidentRuleDataResponse, **kwargs):
        """
        Response with a single incident rule.

        :param data: Incident rule data in a response.
        :type data: IncidentRuleDataResponse
        """
        super().__init__(kwargs)

        self_.data = data
