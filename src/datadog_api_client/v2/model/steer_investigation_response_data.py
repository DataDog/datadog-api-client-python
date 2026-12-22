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
    from datadog_api_client.v2.model.steer_investigation_response_data_attributes import (
        SteerInvestigationResponseDataAttributes,
    )
    from datadog_api_client.v2.model.steer_investigation_response_type import SteerInvestigationResponseType


class SteerInvestigationResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.steer_investigation_response_data_attributes import (
            SteerInvestigationResponseDataAttributes,
        )
        from datadog_api_client.v2.model.steer_investigation_response_type import SteerInvestigationResponseType

        return {
            "attributes": (SteerInvestigationResponseDataAttributes,),
            "id": (str,),
            "type": (SteerInvestigationResponseType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SteerInvestigationResponseDataAttributes,
        id: str,
        type: SteerInvestigationResponseType,
        **kwargs,
    ):
        """
        Data for the steer investigation response.

        :param attributes: Attributes for the steer investigation response.
        :type attributes: SteerInvestigationResponseDataAttributes

        :param id: The unique identifier of the steering message. Same value as ``steer_request_uuid``.
        :type id: str

        :param type: The resource type for steer investigation responses.
        :type type: SteerInvestigationResponseType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
