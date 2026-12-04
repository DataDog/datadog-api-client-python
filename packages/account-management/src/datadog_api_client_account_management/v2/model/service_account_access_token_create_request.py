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
    from datadog_api_client_account_management.v2.model.service_account_access_token_create_data import (
        ServiceAccountAccessTokenCreateData,
    )


class ServiceAccountAccessTokenCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.service_account_access_token_create_data import (
            ServiceAccountAccessTokenCreateData,
        )

        return {
            "data": (ServiceAccountAccessTokenCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ServiceAccountAccessTokenCreateData, **kwargs):
        """
        Request used to create a service account access token.

        :param data: Object used to create a service account access token.
        :type data: ServiceAccountAccessTokenCreateData
        """
        super().__init__(kwargs)

        self_.data = data
