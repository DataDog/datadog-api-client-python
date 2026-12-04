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
    from datadog_api_client_case_management.v2.model.project_update_attributes import ProjectUpdateAttributes
    from datadog_api_client_case_management.v2.model.project_resource_type import ProjectResourceType


class ProjectUpdate(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.project_update_attributes import ProjectUpdateAttributes
        from datadog_api_client_case_management.v2.model.project_resource_type import ProjectResourceType

        return {
            "attributes": (ProjectUpdateAttributes,),
            "type": (ProjectResourceType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, type: ProjectResourceType, attributes: Union[ProjectUpdateAttributes, UnsetType] = unset, **kwargs
    ):
        """
        Project update.

        :param attributes: Project update attributes.
        :type attributes: ProjectUpdateAttributes, optional

        :param type: Project resource type.
        :type type: ProjectResourceType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.type = type
