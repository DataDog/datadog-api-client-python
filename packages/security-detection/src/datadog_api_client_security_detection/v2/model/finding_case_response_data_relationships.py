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
    from datadog_api_client_security_detection.v2.model.relationship_to_user import RelationshipToUser
    from datadog_api_client_security_detection.v2.model.case_management_project import CaseManagementProject


class FindingCaseResponseDataRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.relationship_to_user import RelationshipToUser
        from datadog_api_client_security_detection.v2.model.case_management_project import CaseManagementProject

        return {
            "created_by": (RelationshipToUser,),
            "modified_by": (RelationshipToUser,),
            "project": (CaseManagementProject,),
        }

    attribute_map = {
        "created_by": "created_by",
        "modified_by": "modified_by",
        "project": "project",
    }

    def __init__(
        self_,
        created_by: Union[RelationshipToUser, UnsetType] = unset,
        modified_by: Union[RelationshipToUser, UnsetType] = unset,
        project: Union[CaseManagementProject, UnsetType] = unset,
        **kwargs,
    ):
        """
        Relationships of the case.

        :param created_by: Relationship to user.
        :type created_by: RelationshipToUser, optional

        :param modified_by: Relationship to user.
        :type modified_by: RelationshipToUser, optional

        :param project: Case management project.
        :type project: CaseManagementProject, optional
        """
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if modified_by is not unset:
            kwargs["modified_by"] = modified_by
        if project is not unset:
            kwargs["project"] = project
        super().__init__(kwargs)
