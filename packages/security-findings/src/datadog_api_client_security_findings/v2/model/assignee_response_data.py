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
    from datadog_api_client_security_findings.v2.model.assignee_response_data_attributes import (
        AssigneeResponseDataAttributes,
    )
    from datadog_api_client_security_findings.v2.model.assignee_data_type import AssigneeDataType


class AssigneeResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.assignee_response_data_attributes import (
            AssigneeResponseDataAttributes,
        )
        from datadog_api_client_security_findings.v2.model.assignee_data_type import AssigneeDataType

        return {
            "attributes": (AssigneeResponseDataAttributes,),
            "id": (str,),
            "type": (AssigneeDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: AssigneeResponseDataAttributes, id: str, type: AssigneeDataType, **kwargs):
        """
        Data of the assignee response.

        :param attributes: Attributes of the assignee response.
        :type attributes: AssigneeResponseDataAttributes

        :param id: Unique identifier of the assignee request.
        :type id: str

        :param type: Assignee resource type.
        :type type: AssigneeDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
