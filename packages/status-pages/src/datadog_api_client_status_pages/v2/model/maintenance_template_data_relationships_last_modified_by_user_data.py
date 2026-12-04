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
    from datadog_api_client_status_pages.v2.model.status_pages_user_type import StatusPagesUserType


class MaintenanceTemplateDataRelationshipsLastModifiedByUserData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_status_pages.v2.model.status_pages_user_type import StatusPagesUserType

        return {
            "id": (str,),
            "type": (StatusPagesUserType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(self_, id: str, type: StatusPagesUserType, **kwargs):
        """
        The data object identifying the Datadog user who last modified the maintenance template.

        :param id: The ID of the Datadog user who last modified the maintenance template.
        :type id: str

        :param type: Users resource type.
        :type type: StatusPagesUserType
        """
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
