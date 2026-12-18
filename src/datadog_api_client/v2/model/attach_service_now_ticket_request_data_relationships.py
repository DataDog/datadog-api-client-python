# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.findings import Findings
    from datadog_api_client.v2.model.case_management_integration_template import CaseManagementIntegrationTemplate
    from datadog_api_client.v2.model.case_management_project import CaseManagementProject


class AttachServiceNowTicketRequestDataRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.findings import Findings
        from datadog_api_client.v2.model.case_management_integration_template import CaseManagementIntegrationTemplate
        from datadog_api_client.v2.model.case_management_project import CaseManagementProject

        return {
            "findings": (Findings,),
            "integration_template": (CaseManagementIntegrationTemplate,),
            "project": (CaseManagementProject,),
        }

    attribute_map = {
        "findings": "findings",
        "integration_template": "integration_template",
        "project": "project",
    }

    def __init__(
        self_,
        findings: Findings,
        integration_template: Union[CaseManagementIntegrationTemplate, UnsetType] = unset,
        project: Union[CaseManagementProject, UnsetType] = unset,
        **kwargs,
    ):
        """
        Relationships of the ServiceNow ticket to attach security findings to.

        :param findings: A list of security findings.
        :type findings: Findings

        :param integration_template: Work Management integration template.
        :type integration_template: CaseManagementIntegrationTemplate, optional

        :param project: Work Management project.
        :type project: CaseManagementProject, optional
        """
        if integration_template is not unset:
            kwargs["integration_template"] = integration_template
        if project is not unset:
            kwargs["project"] = project
        super().__init__(kwargs)

        self_.findings = findings
