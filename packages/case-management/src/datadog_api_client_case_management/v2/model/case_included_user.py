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
    from datadog_api_client_case_management.v2.model.case_included_user_attributes import CaseIncludedUserAttributes
    from datadog_api_client_case_management.v2.model.user_resource_type import UserResourceType


class CaseIncludedUser(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_included_user_attributes import CaseIncludedUserAttributes
        from datadog_api_client_case_management.v2.model.user_resource_type import UserResourceType

        return {
            "attributes": (CaseIncludedUserAttributes,),
            "id": (str,),
            "type": (UserResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: UserResourceType,
        attributes: Union[CaseIncludedUserAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        A user referenced by the ``assignee`` , ``created_by`` or ``modified_by`` relationships of a work item.

        :param attributes: Attributes of a user referenced by a work item.
        :type attributes: CaseIncludedUserAttributes, optional

        :param id: The UUID of the user.
        :type id: str

        :param type: User resource type.
        :type type: UserResourceType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
