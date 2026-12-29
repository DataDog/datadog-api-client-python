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
    from datadog_api_client.v2.model.resume_investigation_response_data_attributes import (
        ResumeInvestigationResponseDataAttributes,
    )
    from datadog_api_client.v2.model.resume_investigation_response_type import ResumeInvestigationResponseType


class ResumeInvestigationResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.resume_investigation_response_data_attributes import (
            ResumeInvestigationResponseDataAttributes,
        )
        from datadog_api_client.v2.model.resume_investigation_response_type import ResumeInvestigationResponseType

        return {
            "attributes": (ResumeInvestigationResponseDataAttributes,),
            "id": (str,),
            "type": (ResumeInvestigationResponseType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ResumeInvestigationResponseDataAttributes,
        id: str,
        type: ResumeInvestigationResponseType,
        **kwargs,
    ):
        """
        Data for the resume investigation response.

        :param attributes: Attributes for the resume investigation response.
        :type attributes: ResumeInvestigationResponseDataAttributes

        :param id: The unique identifier of the follow-up message that starts the resumed attempt. Same value as ``steer_request_uuid``.
        :type id: str

        :param type: The resource type for resume investigation responses.
        :type type: ResumeInvestigationResponseType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
