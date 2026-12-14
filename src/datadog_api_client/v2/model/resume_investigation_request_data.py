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
    from datadog_api_client.v2.model.resume_investigation_request_data_attributes import (
        ResumeInvestigationRequestDataAttributes,
    )
    from datadog_api_client.v2.model.resume_investigation_request_type import ResumeInvestigationRequestType


class ResumeInvestigationRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.resume_investigation_request_data_attributes import (
            ResumeInvestigationRequestDataAttributes,
        )
        from datadog_api_client.v2.model.resume_investigation_request_type import ResumeInvestigationRequestType

        return {
            "attributes": (ResumeInvestigationRequestDataAttributes,),
            "type": (ResumeInvestigationRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: ResumeInvestigationRequestDataAttributes, type: ResumeInvestigationRequestType, **kwargs
    ):
        """
        Data for the resume investigation request.

        :param attributes: Attributes for the resume investigation request.
        :type attributes: ResumeInvestigationRequestDataAttributes

        :param type: The resource type for resume investigation requests.
        :type type: ResumeInvestigationRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
