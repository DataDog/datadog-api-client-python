# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_incident_response.v2.model.attachment_data import AttachmentData
    from datadog_api_client_incident_response.v2.model.attachment_included import AttachmentIncluded
    from datadog_api_client_incident_response.v2.model.incident_user_data import IncidentUserData


class AttachmentArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.attachment_data import AttachmentData
        from datadog_api_client_incident_response.v2.model.attachment_included import AttachmentIncluded

        return {
            "data": ([AttachmentData],),
            "included": ([AttachmentIncluded],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_,
        data: List[AttachmentData],
        included: Union[List[Union[AttachmentIncluded, IncidentUserData]], UnsetType] = unset,
        **kwargs,
    ):
        """
        A list of incident attachments.

        :param data: An array of attachment data objects.
        :type data: [AttachmentData]

        :param included: A list of related objects included in the response.
        :type included: [AttachmentIncluded], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
