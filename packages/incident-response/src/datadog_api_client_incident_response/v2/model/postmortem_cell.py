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
    from datadog_api_client_incident_response.v2.model.postmortem_cell_attributes import PostmortemCellAttributes
    from datadog_api_client_incident_response.v2.model.postmortem_cell_type import PostmortemCellType


class PostmortemCell(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_incident_response.v2.model.postmortem_cell_attributes import PostmortemCellAttributes
        from datadog_api_client_incident_response.v2.model.postmortem_cell_type import PostmortemCellType

        return {
            "attributes": (PostmortemCellAttributes,),
            "type": (PostmortemCellType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: PostmortemCellAttributes, type: PostmortemCellType, **kwargs):
        """
        A cell in the postmortem, in the format of a Notebooks API cell

        :param attributes: Attributes of a postmortem cell
        :type attributes: PostmortemCellAttributes

        :param type: The postmortem cell resource type.
        :type type: PostmortemCellType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
