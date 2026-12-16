# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.incident_postmortem_status import IncidentPostmortemStatus


class IncidentPostmortemResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.incident_postmortem_status import IncidentPostmortemStatus

        return {
            "created": (datetime,),
            "document_id": (str,),
            "document_type": (str,),
            "document_url": (str,),
            "modified": (datetime,),
            "status": (IncidentPostmortemStatus,),
            "title": (str,),
        }

    attribute_map = {
        "created": "created",
        "document_id": "document_id",
        "document_type": "document_type",
        "document_url": "document_url",
        "modified": "modified",
        "status": "status",
        "title": "title",
    }

    def __init__(
        self_,
        created: datetime,
        document_id: str,
        document_type: str,
        document_url: str,
        modified: datetime,
        status: IncidentPostmortemStatus,
        title: str,
        **kwargs,
    ):
        """
        Attributes of an incident postmortem.

        :param created: Timestamp when the postmortem was created.
        :type created: datetime

        :param document_id: The ID of the postmortem document in the platform that stores it. Empty when the
            platform is not recognized.
        :type document_id: str

        :param document_type: The platform that stores the postmortem document: ``datadog_notebooks`` , ``confluence`` ,
            ``google_docs`` , or ``notion``. Empty when the platform is not recognized.
        :type document_type: str

        :param document_url: The URL of the postmortem document.
        :type document_url: str

        :param modified: Timestamp when the postmortem was last modified.
        :type modified: datetime

        :param status: The review status of the postmortem.
        :type status: IncidentPostmortemStatus

        :param title: The title of the postmortem document.
        :type title: str
        """
        super().__init__(kwargs)

        self_.created = created
        self_.document_id = document_id
        self_.document_type = document_type
        self_.document_url = document_url
        self_.modified = modified
        self_.status = status
        self_.title = title
