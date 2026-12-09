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
    from datadog_api_client.v2.model.resume_investigation_response_data import ResumeInvestigationResponseData


class ResumeInvestigationResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.resume_investigation_response_data import ResumeInvestigationResponseData

        return {
            "data": (ResumeInvestigationResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ResumeInvestigationResponseData, **kwargs):
        """
        Response after resuming an investigation.

        :param data: Data for the resume investigation response.
        :type data: ResumeInvestigationResponseData
        """
        super().__init__(kwargs)

        self_.data = data
