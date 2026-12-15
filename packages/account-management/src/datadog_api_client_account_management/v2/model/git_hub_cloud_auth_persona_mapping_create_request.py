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
    from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_persona_mapping_create_data import (
        GitHubCloudAuthPersonaMappingCreateData,
    )


class GitHubCloudAuthPersonaMappingCreateRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.git_hub_cloud_auth_persona_mapping_create_data import (
            GitHubCloudAuthPersonaMappingCreateData,
        )

        return {
            "data": (GitHubCloudAuthPersonaMappingCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GitHubCloudAuthPersonaMappingCreateData, **kwargs):
        """
        Request used to create a GitHub cloud authentication persona mapping.

        :param data: Data for creating a GitHub cloud authentication persona mapping.
        :type data: GitHubCloudAuthPersonaMappingCreateData
        """
        super().__init__(kwargs)

        self_.data = data
