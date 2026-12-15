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
    from datadog_api_client_security_findings.v2.model.assignee_request_data_attributes import (
        AssigneeRequestDataAttributes,
    )
    from datadog_api_client_security_findings.v2.model.assignee_request_data_relationships import (
        AssigneeRequestDataRelationships,
    )
    from datadog_api_client_security_findings.v2.model.assignee_data_type import AssigneeDataType


class AssigneeRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.assignee_request_data_attributes import (
            AssigneeRequestDataAttributes,
        )
        from datadog_api_client_security_findings.v2.model.assignee_request_data_relationships import (
            AssigneeRequestDataRelationships,
        )
        from datadog_api_client_security_findings.v2.model.assignee_data_type import AssigneeDataType

        return {
            "attributes": (AssigneeRequestDataAttributes,),
            "id": (str,),
            "relationships": (AssigneeRequestDataRelationships,),
            "type": (AssigneeDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        relationships: AssigneeRequestDataRelationships,
        type: AssigneeDataType,
        attributes: Union[AssigneeRequestDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data of the assignee request.

        :param attributes: Attributes of the assignee request.
        :type attributes: AssigneeRequestDataAttributes, optional

        :param id: Unique identifier of the assignee request.
        :type id: str, optional

        :param relationships: Relationships of the assignee request.
        :type relationships: AssigneeRequestDataRelationships

        :param type: Assignee resource type.
        :type type: AssigneeDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        super().__init__(kwargs)

        self_.relationships = relationships
        self_.type = type
