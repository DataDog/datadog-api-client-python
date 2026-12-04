# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_security_findings.v2.model.create_linear_issue_request_data import (
        CreateLinearIssueRequestData,
    )


class CreateLinearIssueRequestArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_findings.v2.model.create_linear_issue_request_data import (
            CreateLinearIssueRequestData,
        )

        return {
            "data": ([CreateLinearIssueRequestData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[CreateLinearIssueRequestData], **kwargs):
        """
        List of requests to create Linear issues for security findings.

        :param data: Array of Linear issue creation request data objects.
        :type data: [CreateLinearIssueRequestData]
        """
        super().__init__(kwargs)

        self_.data = data
