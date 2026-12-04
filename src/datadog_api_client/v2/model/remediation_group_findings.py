# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.remediation_group_findings_by_severity import RemediationGroupFindingsBySeverity


class RemediationGroupFindings(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.remediation_group_findings_by_severity import (
            RemediationGroupFindingsBySeverity,
        )

        return {
            "by_severity": (RemediationGroupFindingsBySeverity,),
            "query": (str,),
            "total": (int,),
        }

    attribute_map = {
        "by_severity": "by_severity",
        "query": "query",
        "total": "total",
    }

    def __init__(self_, by_severity: RemediationGroupFindingsBySeverity, query: str, total: int, **kwargs):
        """
        The group's findings: their counts and the query that selects them. The counts are of the group's open
        findings or, for a closed group with no open findings, of its auto-closed findings. The counts include every
        finding in the group, including findings that don't match ``filter[query]``.

        :param by_severity: Number of the group's findings for each value of their ``@severity`` attribute. The response includes every
            level, including levels with a count of zero.
        :type by_severity: RemediationGroupFindingsBySeverity

        :param query: Query that selects exactly the findings that the counts cover, to use with the
            `search security findings endpoint <https://docs.datadoghq.com/api/latest/security-monitoring/#search-security-findings>`_.
            It contains the grouping definition's search, the ``@finding_type`` it covers, and one exact term for each
            field that identifies the group, such as ``repository_id`` , ``ecosystem`` , and ``package_name`` for
            ``package_update``. It searches for ``@status:auto_closed`` findings when the counts are of auto-closed
            findings. For ``cloudvm.image_update`` , it matches findings with no ``@git.repository_id`` when
            ``repository_id`` is ``unknown`` , and matches ``grouping_location`` against ``@code_location.filename`` , or
            against ``@container_image.repository`` for findings with no file.
        :type query: str

        :param total: Number of findings in the group that the counts cover.
        :type total: int
        """
        super().__init__(kwargs)

        self_.by_severity = by_severity
        self_.query = query
        self_.total = total
