# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.create_attachment_request_data_attributes import (
        CreateAttachmentRequestDataAttributes,
    )
    from datadog_api_client_incident_response.v2.model.incident_attachment_type import IncidentAttachmentType


class CreateAttachmentRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.create_attachment_request_data_attributes import (
            CreateAttachmentRequestDataAttributes,
        )
        from datadog_api_client_incident_response.v2.model.incident_attachment_type import IncidentAttachmentType

        return {
            "attributes": (CreateAttachmentRequestDataAttributes,),
            "id": (str,),
            "type": (IncidentAttachmentType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        type: IncidentAttachmentType,
        attributes: Union[CreateAttachmentRequestDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attachment data for a create request.

        :param attributes: The attributes for creating an attachment.
        :type attributes: CreateAttachmentRequestDataAttributes, optional

        :param id: The unique identifier of the attachment.
        :type id: str, optional

        :param type: The incident attachment resource type.
        :type type: IncidentAttachmentType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.type = type
