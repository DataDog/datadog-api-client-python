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
    from datadog_api_client_account_management.v2.model.user_authorized_client_relationship_scope_data import (
        UserAuthorizedClientRelationshipScopeData,
    )


class UserAuthorizedClientRelationshipScopes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.user_authorized_client_relationship_scope_data import (
            UserAuthorizedClientRelationshipScopeData,
        )

        return {
            "data": ([UserAuthorizedClientRelationshipScopeData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[UserAuthorizedClientRelationshipScopeData], **kwargs):
        """
        Relationship to the scopes granted to the OAuth2 client.

        :param data: List of scope relationship data objects.
        :type data: [UserAuthorizedClientRelationshipScopeData]
        """
        super().__init__(kwargs)

        self_.data = data
