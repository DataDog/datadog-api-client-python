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
    from datadog_api_client_error_tracking.v2.model.issue_state_change_author_relationship import (
        IssueStateChangeAuthorRelationship,
    )


class IssueStateChangeRelationships(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state_change_author_relationship import (
            IssueStateChangeAuthorRelationship,
        )

        return {
            "author": (IssueStateChangeAuthorRelationship,),
        }

    attribute_map = {
        "author": "author",
    }

    def __init__(self_, author: Union[IssueStateChangeAuthorRelationship, UnsetType] = unset, **kwargs):
        """
        Relationship between the state change and other resources.

        :param author: The user who changed the state. Its ``user`` resource is included when the caller has the ``user_access_read``
            permission and the user exists.
            Absent when Error Tracking changed the state: ``reason`` says why.
        :type author: IssueStateChangeAuthorRelationship, optional
        """
        if author is not unset:
            kwargs["author"] = author
        super().__init__(kwargs)
