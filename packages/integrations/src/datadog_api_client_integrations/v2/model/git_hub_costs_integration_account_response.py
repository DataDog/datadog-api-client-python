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
    from datadog_api_client_integrations.v2.model.git_hub_costs_integration_account_response_data import (
        GitHubCostsIntegrationAccountResponseData,
    )


class GitHubCostsIntegrationAccountResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.git_hub_costs_integration_account_response_data import (
            GitHubCostsIntegrationAccountResponseData,
        )

        return {
            "data": (GitHubCostsIntegrationAccountResponseData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: GitHubCostsIntegrationAccountResponseData, **kwargs):
        """
        Response payload for a single GitHub Costs integration account.

        :param data: Data envelope of a GitHub Costs integration account, including server-assigned identity.
        :type data: GitHubCostsIntegrationAccountResponseData
        """
        super().__init__(kwargs)

        self_.data = data
