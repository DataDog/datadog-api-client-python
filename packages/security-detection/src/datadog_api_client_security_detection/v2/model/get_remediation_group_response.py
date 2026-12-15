# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.remediation_group_data import RemediationGroupData
    from datadog_api_client_security_detection.v2.model.finding_case_response_data import FindingCaseResponseData


class GetRemediationGroupResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.remediation_group_data import RemediationGroupData
        from datadog_api_client_security_detection.v2.model.finding_case_response_data import FindingCaseResponseData

        return {
            "data": (RemediationGroupData,),
            "included": ([FindingCaseResponseData],),
        }

    attribute_map = {
        "data": "data",
        "included": "included",
    }

    def __init__(
        self_, data: RemediationGroupData, included: Union[List[FindingCaseResponseData], UnsetType] = unset, **kwargs
    ):
        """
        A remediation group.

        :param data: A remediation group.
        :type data: RemediationGroupData

        :param included: The group's case, when the group has one.
        :type included: [FindingCaseResponseData], optional
        """
        if included is not unset:
            kwargs["included"] = included
        super().__init__(kwargs)

        self_.data = data
