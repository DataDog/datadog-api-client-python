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
    from datadog_api_client_account_management.v2.model.user_override_identity_provider_data import (
        UserOverrideIdentityProviderData,
    )


class UserOverrideIdentityProvidersResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.user_override_identity_provider_data import (
            UserOverrideIdentityProviderData,
        )

        return {
            "data": ([UserOverrideIdentityProviderData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[UserOverrideIdentityProviderData], **kwargs):
        """
        Response containing a user's identity provider overrides.

        :param data: List of user identity provider override data objects.
        :type data: [UserOverrideIdentityProviderData]
        """
        super().__init__(kwargs)

        self_.data = data
