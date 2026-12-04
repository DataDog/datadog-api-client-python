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
    from datadog_api_client.v2.model.remediation_group_findings import RemediationGroupFindings
    from datadog_api_client.v2.model.remediation_group_image_update import RemediationGroupImageUpdate
    from datadog_api_client.v2.model.remediation_group_owners import RemediationGroupOwners
    from datadog_api_client.v2.model.remediation_group_package_update import RemediationGroupPackageUpdate
    from datadog_api_client.v2.model.remediation_group_status import RemediationGroupStatus


class RemediationGroupAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.remediation_group_findings import RemediationGroupFindings
        from datadog_api_client.v2.model.remediation_group_image_update import RemediationGroupImageUpdate
        from datadog_api_client.v2.model.remediation_group_owners import RemediationGroupOwners
        from datadog_api_client.v2.model.remediation_group_package_update import RemediationGroupPackageUpdate
        from datadog_api_client.v2.model.remediation_group_status import RemediationGroupStatus

        return {
            "assignee_id": (str,),
            "findings": (RemediationGroupFindings,),
            "grouping_definition_id": (str,),
            "image_update": (RemediationGroupImageUpdate,),
            "owners": (RemediationGroupOwners,),
            "package_update": (RemediationGroupPackageUpdate,),
            "status": (RemediationGroupStatus,),
            "title": (str,),
        }

    attribute_map = {
        "assignee_id": "assignee_id",
        "findings": "findings",
        "grouping_definition_id": "grouping_definition_id",
        "image_update": "image_update",
        "owners": "owners",
        "package_update": "package_update",
        "status": "status",
        "title": "title",
    }

    def __init__(
        self_,
        findings: RemediationGroupFindings,
        grouping_definition_id: str,
        owners: RemediationGroupOwners,
        status: RemediationGroupStatus,
        title: str,
        assignee_id: Union[str, UnsetType] = unset,
        image_update: Union[RemediationGroupImageUpdate, UnsetType] = unset,
        package_update: Union[RemediationGroupPackageUpdate, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a remediation group. Each group includes one kind object, ``package_update`` or ``image_update`` ,
        depending on its grouping definition.

        :param assignee_id: UUID of the user assigned to the group's case. Omitted when the group has no case or no assignee.
        :type assignee_id: str, optional

        :param findings: The group's findings: their counts and the query that selects them. The counts are of the group's open
            findings or, for a closed group with no open findings, of its auto-closed findings. The counts include every
            finding in the group, including findings that don't match ``filter[query]``.
        :type findings: RemediationGroupFindings

        :param grouping_definition_id: Grouping definition that formed the group: ``sca.package_update`` or ``cloudvm.image_update``.
        :type grouping_definition_id: str

        :param image_update: A container image, base image, or package to upgrade, for a group of host and container vulnerabilities
            ( ``cloudvm.image_update`` ). The group gathers the open vulnerabilities of running production images that have
            a fix available, and groups them by ``repository_id`` , ``grouping_location`` , ``remediation_kind`` , and ``action``.
        :type image_update: RemediationGroupImageUpdate, optional

        :param owners: Who should fix the group: the code owners of the group's findings, from their ``@git.codeowners`` attribute,
            and their Datadog teams, from their ``team`` tag. A group with no owners has empty ``items`` and a ``total`` of 0.
        :type owners: RemediationGroupOwners

        :param package_update: A package to update in a repository, for a group of library vulnerabilities ( ``sca.package_update`` ). The group
            gathers the open vulnerabilities of direct dependencies that have a recommended fix, and groups them by
            ``@git.repository_id`` , ``@vulnerability.stack.ecosystem`` , and ``@remediation.recommended.name``.
        :type package_update: RemediationGroupPackageUpdate, optional

        :param status: Where the group's remediation stands, from its case: ``triage`` when the group has no case, then ``open`` ,
            ``in_progress`` , or ``closed`` , following the status of the case. The status follows the group's findings within
            an hour.
        :type status: RemediationGroupStatus

        :param title: Title of the group, which describes the change to make.
        :type title: str
        """
        if assignee_id is not unset:
            kwargs["assignee_id"] = assignee_id
        if image_update is not unset:
            kwargs["image_update"] = image_update
        if package_update is not unset:
            kwargs["package_update"] = package_update
        super().__init__(kwargs)

        self_.findings = findings
        self_.grouping_definition_id = grouping_definition_id
        self_.owners = owners
        self_.status = status
        self_.title = title
