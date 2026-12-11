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
    from datadog_api_client_security_detection.v2.model.finding_linear_issue_result import FindingLinearIssueResult


class FindingLinearIssue(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.finding_linear_issue_result import FindingLinearIssueResult

        return {
            "error_message": (str,),
            "result": (FindingLinearIssueResult,),
            "status": (str,),
        }

    attribute_map = {
        "error_message": "error_message",
        "result": "result",
        "status": "status",
    }

    def __init__(
        self_,
        error_message: Union[str, UnsetType] = unset,
        result: Union[FindingLinearIssueResult, UnsetType] = unset,
        status: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Linear issue associated with the case.

        :param error_message: Error message if the Linear issue creation failed.
        :type error_message: str, optional

        :param result: Result of the Linear issue creation.
        :type result: FindingLinearIssueResult, optional

        :param status: Status of the Linear issue creation. Can be "COMPLETED" if the Linear issue was created successfully, or "FAILED" if the Linear issue creation failed.
        :type status: str, optional
        """
        if error_message is not unset:
            kwargs["error_message"] = error_message
        if result is not unset:
            kwargs["result"] = result
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
