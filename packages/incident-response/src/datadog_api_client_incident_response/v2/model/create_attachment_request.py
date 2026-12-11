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
    from datadog_api_client_incident_response.v2.model.create_attachment_request_data import CreateAttachmentRequestData


class CreateAttachmentRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.create_attachment_request_data import (
            CreateAttachmentRequestData,
        )

        return {
            "data": (CreateAttachmentRequestData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: Union[CreateAttachmentRequestData, UnsetType] = unset, **kwargs):
        """
        Create request for an attachment.

        :param data: Attachment data for a create request.
        :type data: CreateAttachmentRequestData, optional
        """
        if data is not unset:
            kwargs["data"] = data
        super().__init__(kwargs)
