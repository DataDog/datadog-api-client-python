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
    from datadog_api_client_error_tracking.v2.model.issue_pull_request_attributes import IssuePullRequestAttributes
    from datadog_api_client_error_tracking.v2.model.issue_pull_request_type import IssuePullRequestType


class IssuePullRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_pull_request_attributes import IssuePullRequestAttributes
        from datadog_api_client_error_tracking.v2.model.issue_pull_request_type import IssuePullRequestType

        return {
            "attributes": (IssuePullRequestAttributes,),
            "id": (str,),
            "type": (IssuePullRequestType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: IssuePullRequestAttributes, id: str, type: IssuePullRequestType, **kwargs):
        """
        A pull request linked to an issue.

        :param attributes: Object containing the information of a pull request linked to an issue.
        :type attributes: IssuePullRequestAttributes

        :param id: Pull request link identifier.
        :type id: str

        :param type: Type of the object.
        :type type: IssuePullRequestType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
