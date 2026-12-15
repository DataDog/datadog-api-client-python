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
    from datadog_api_client_error_tracking.v2.model.issue_state_change_attributes import IssueStateChangeAttributes
    from datadog_api_client_error_tracking.v2.model.issue_state_change_relationships import (
        IssueStateChangeRelationships,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_type import IssueStateChangeType
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_unknown_attributes import (
        IssueStateChangeByUnknownAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_user_attributes import (
        IssueStateChangeByUserAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_public_api_attributes import (
        IssueStateChangeByPublicApiAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_bits_error_tracking_attributes import (
        IssueStateChangeByBitsErrorTrackingAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_assignment_attributes import (
        IssueStateChangeByAssignmentAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_creation_attributes import (
        IssueStateChangeByCaseCreationAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_case_sync_attributes import (
        IssueStateChangeByCaseSyncAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_undetected_recommendations_attributes import (
        IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_naive_attributes import (
        IssueStateChangeByAutoResolveNaiveAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_auto_resolve_version_aware_attributes import (
        IssueStateChangeByAutoResolveVersionAwareAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_naive_attributes import (
        IssueStateChangeByRegressionNaiveAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_regression_version_aware_attributes import (
        IssueStateChangeByRegressionVersionAwareAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_issue_watch_attributes import (
        IssueStateChangeByIssueWatchAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issue_state_change_by_pull_request_link_attributes import (
        IssueStateChangeByPullRequestLinkAttributes,
    )


class IssueStateChange(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state_change_attributes import IssueStateChangeAttributes
        from datadog_api_client_error_tracking.v2.model.issue_state_change_relationships import (
            IssueStateChangeRelationships,
        )
        from datadog_api_client_error_tracking.v2.model.issue_state_change_type import IssueStateChangeType

        return {
            "attributes": (IssueStateChangeAttributes,),
            "id": (str,),
            "relationships": (IssueStateChangeRelationships,),
            "type": (IssueStateChangeType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[
            IssueStateChangeAttributes,
            IssueStateChangeByUnknownAttributes,
            IssueStateChangeByUserAttributes,
            IssueStateChangeByPublicApiAttributes,
            IssueStateChangeByBitsErrorTrackingAttributes,
            IssueStateChangeByAssignmentAttributes,
            IssueStateChangeByCaseCreationAttributes,
            IssueStateChangeByCaseSyncAttributes,
            IssueStateChangeByAutoResolveUndetectedRecommendationsAttributes,
            IssueStateChangeByAutoResolveNaiveAttributes,
            IssueStateChangeByAutoResolveVersionAwareAttributes,
            IssueStateChangeByRegressionNaiveAttributes,
            IssueStateChangeByRegressionVersionAwareAttributes,
            IssueStateChangeByIssueWatchAttributes,
            IssueStateChangeByPullRequestLinkAttributes,
        ],
        id: str,
        type: IssueStateChangeType,
        relationships: Union[IssueStateChangeRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        A change in the issue's state.

        :param attributes: Object containing the information of a state change. Its ``reason`` explains why the state changed and
            determines which other attributes are present.
        :type attributes: IssueStateChangeAttributes

        :param id: State change identifier.
        :type id: str

        :param relationships: Relationship between the state change and other resources.
        :type relationships: IssueStateChangeRelationships, optional

        :param type: Type of the object.
        :type type: IssueStateChangeType
        """
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
