# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_update import (
        OpenAIComplianceIntegrationAccountAuthenticationUpdate,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_request import (
        OpenAIComplianceIntegrationDataflowsRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_update import (
        OpenAIComplianceIntegrationAccountSettingsUpdate,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_update import (
        OpenAIComplianceIntegrationAccountBearerTokenAuthUpdate,
    )


class OpenAIComplianceIntegrationAccountUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_update import (
            OpenAIComplianceIntegrationAccountAuthenticationUpdate,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_request import (
            OpenAIComplianceIntegrationDataflowsRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_update import (
            OpenAIComplianceIntegrationAccountSettingsUpdate,
        )

        return {
            "authentication": (OpenAIComplianceIntegrationAccountAuthenticationUpdate,),
            "dataflows": (OpenAIComplianceIntegrationDataflowsRequest,),
            "name": (str,),
            "settings": (OpenAIComplianceIntegrationAccountSettingsUpdate,),
        }

    attribute_map = {
        "authentication": "authentication",
        "dataflows": "dataflows",
        "name": "name",
        "settings": "settings",
    }

    def __init__(
        self_,
        authentication: Union[
            OpenAIComplianceIntegrationAccountAuthenticationUpdate,
            OpenAIComplianceIntegrationAccountBearerTokenAuthUpdate,
            UnsetType,
        ] = unset,
        dataflows: Union[OpenAIComplianceIntegrationDataflowsRequest, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        settings: Union[OpenAIComplianceIntegrationAccountSettingsUpdate, UnsetType] = unset,
        **kwargs,
    ):
        """
        Writable attributes used to update an OpenAI Compliance integration account. Every field is optional. Only the provided fields are changed. When ``dataflows`` is provided, only the dataflow IDs in the request are modified. Dataflows omitted from the map keep their current configuration.

        :param authentication: Authentication for updating the OpenAI Compliance integration account. Exactly one method is set.
        :type authentication: OpenAIComplianceIntegrationAccountAuthenticationUpdate, optional

        :param dataflows: Data Datadog collects from OpenAI Compliance, keyed by dataflow ID. Each dataflow turns on a distinct type of collection. Set ``enabled`` to start or stop a dataflow. Every dataflow defaults to ``false`` when the account is created. On update, omitted fields keep their current values. Every dataflow requires a ChatGPT Enterprise or Edu workspace. If the workspace's Compliance API IP allowlist has entries, it must include the Datadog Webhooks IP ranges. If you enable a dataflow without these, Datadog stores the setting but collects no data. Logs older than 18 hours are not imported.
        :type dataflows: OpenAIComplianceIntegrationDataflowsRequest, optional

        :param name: Human-readable name of the OpenAI Compliance integration account.
        :type name: str, optional

        :param settings: Settings for updating the OpenAI Compliance integration account. Only the provided fields are changed.
        :type settings: OpenAIComplianceIntegrationAccountSettingsUpdate, optional
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        if name is not unset:
            kwargs["name"] = name
        if settings is not unset:
            kwargs["settings"] = settings
        super().__init__(kwargs)
