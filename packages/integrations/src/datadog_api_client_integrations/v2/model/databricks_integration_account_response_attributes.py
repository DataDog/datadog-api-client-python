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
    from datadog_api_client_integrations.v2.model.databricks_integration_account_authentication_response import (
        DatabricksIntegrationAccountAuthenticationResponse,
    )
    from datadog_api_client_integrations.v2.model.databricks_integration_dataflows_response import (
        DatabricksIntegrationDataflowsResponse,
    )
    from datadog_api_client_integrations.v2.model.databricks_integration_account_settings_response import (
        DatabricksIntegrationAccountSettingsResponse,
    )
    from datadog_api_client_integrations.v2.model.databricks_integration_account_o_auth_auth_response import (
        DatabricksIntegrationAccountOAuthAuthResponse,
    )
    from datadog_api_client_integrations.v2.model.databricks_integration_account_private_action_runner_auth_response import (
        DatabricksIntegrationAccountPrivateActionRunnerAuthResponse,
    )
    from datadog_api_client_integrations.v2.model.databricks_integration_account_bearer_token_auth_response import (
        DatabricksIntegrationAccountBearerTokenAuthResponse,
    )


class DatabricksIntegrationAccountResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.databricks_integration_account_authentication_response import (
            DatabricksIntegrationAccountAuthenticationResponse,
        )
        from datadog_api_client_integrations.v2.model.databricks_integration_dataflows_response import (
            DatabricksIntegrationDataflowsResponse,
        )
        from datadog_api_client_integrations.v2.model.databricks_integration_account_settings_response import (
            DatabricksIntegrationAccountSettingsResponse,
        )

        return {
            "authentication": (DatabricksIntegrationAccountAuthenticationResponse,),
            "dataflows": (DatabricksIntegrationDataflowsResponse,),
            "name": (str,),
            "settings": (DatabricksIntegrationAccountSettingsResponse,),
        }

    attribute_map = {
        "authentication": "authentication",
        "dataflows": "dataflows",
        "name": "name",
        "settings": "settings",
    }

    def __init__(
        self_,
        name: str,
        settings: DatabricksIntegrationAccountSettingsResponse,
        authentication: Union[
            DatabricksIntegrationAccountAuthenticationResponse,
            DatabricksIntegrationAccountOAuthAuthResponse,
            DatabricksIntegrationAccountPrivateActionRunnerAuthResponse,
            DatabricksIntegrationAccountBearerTokenAuthResponse,
            UnsetType,
        ] = unset,
        dataflows: Union[DatabricksIntegrationDataflowsResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a Databricks integration account returned in responses.

        :param authentication: Authentication configured on the Databricks integration account. A ``bearer_token`` method indicates an account still on token authentication, which Databricks accepts only on accounts that already use it.
        :type authentication: DatabricksIntegrationAccountAuthenticationResponse, optional

        :param dataflows: Data Datadog collects from Databricks, keyed by dataflow id.
        :type dataflows: DatabricksIntegrationDataflowsResponse, optional

        :param name: Human-readable name of the Databricks integration account.
        :type name: str

        :param settings: Settings configured on the Databricks integration account.
        :type settings: DatabricksIntegrationAccountSettingsResponse
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        super().__init__(kwargs)

        self_.name = name
        self_.settings = settings
