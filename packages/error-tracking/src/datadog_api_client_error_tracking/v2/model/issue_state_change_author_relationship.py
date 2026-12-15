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
    from datadog_api_client_error_tracking.v2.model.issue_user_reference import IssueUserReference


class IssueStateChangeAuthorRelationship(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_user_reference import IssueUserReference

        return {
            "data": (IssueUserReference,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: IssueUserReference, **kwargs):
        """
        The user who changed the state. Its ``user`` resource is included when the caller has the ``user_access_read``
        permission and the user exists.
        Absent when Error Tracking changed the state: ``reason`` says why.

        :param data: A reference to a user, such as the user the issue is assigned to.
        :type data: IssueUserReference
        """
        super().__init__(kwargs)

        self_.data = data
