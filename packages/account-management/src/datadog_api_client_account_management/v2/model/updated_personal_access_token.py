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
    from datadog_api_client_account_management.v2.model.personal_access_token_attributes import (
        PersonalAccessTokenAttributes,
    )
    from datadog_api_client_account_management.v2.model.updated_personal_access_token_relationships import (
        UpdatedPersonalAccessTokenRelationships,
    )
    from datadog_api_client_account_management.v2.model.personal_access_tokens_type import PersonalAccessTokensType


class UpdatedPersonalAccessToken(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.personal_access_token_attributes import (
            PersonalAccessTokenAttributes,
        )
        from datadog_api_client_account_management.v2.model.updated_personal_access_token_relationships import (
            UpdatedPersonalAccessTokenRelationships,
        )
        from datadog_api_client_account_management.v2.model.personal_access_tokens_type import PersonalAccessTokensType

        return {
            "attributes": (PersonalAccessTokenAttributes,),
            "id": (str,),
            "relationships": (UpdatedPersonalAccessTokenRelationships,),
            "type": (PersonalAccessTokensType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: PersonalAccessTokensType,
        attributes: Union[PersonalAccessTokenAttributes, UnsetType] = unset,
        relationships: Union[UpdatedPersonalAccessTokenRelationships, UnsetType] = unset,
        **kwargs,
    ):
        """
        Datadog access token returned by the update endpoint.

        :param attributes: Attributes of an access token.
        :type attributes: PersonalAccessTokenAttributes, optional

        :param id: ID of the access token.
        :type id: str

        :param relationships: Resources related to the access token.
        :type relationships: UpdatedPersonalAccessTokenRelationships, optional

        :param type: Personal access tokens resource type.
        :type type: PersonalAccessTokensType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
