# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_test_optimization.v2.model.commit_coverage_summary_request_attributes import (
        CommitCoverageSummaryRequestAttributes,
    )
    from datadog_api_client_test_optimization.v2.model.commit_coverage_summary_request_type import (
        CommitCoverageSummaryRequestType,
    )


class CommitCoverageSummaryRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_test_optimization.v2.model.commit_coverage_summary_request_attributes import (
            CommitCoverageSummaryRequestAttributes,
        )
        from datadog_api_client_test_optimization.v2.model.commit_coverage_summary_request_type import (
            CommitCoverageSummaryRequestType,
        )

        return {
            "attributes": (CommitCoverageSummaryRequestAttributes,),
            "type": (CommitCoverageSummaryRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: CommitCoverageSummaryRequestAttributes, type: CommitCoverageSummaryRequestType, **kwargs
    ):
        """
        Data object for commit summary request.

        :param attributes: Attributes for requesting code coverage summary for a commit.
        :type attributes: CommitCoverageSummaryRequestAttributes

        :param type: JSON:API type for commit coverage summary request. The value must always be ``ci_app_coverage_commit_summary_request``.
        :type type: CommitCoverageSummaryRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
