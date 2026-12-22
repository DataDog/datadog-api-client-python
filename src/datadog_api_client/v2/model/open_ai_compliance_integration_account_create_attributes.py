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
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_request import (
        OpenAIComplianceIntegrationAccountAuthenticationRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_request import (
        OpenAIComplianceIntegrationDataflowsRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_request import (
        OpenAIComplianceIntegrationAccountSettingsRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_request import (
        OpenAIComplianceIntegrationAccountBearerTokenAuthRequest,
    )


class OpenAIComplianceIntegrationAccountCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_request import (
            OpenAIComplianceIntegrationAccountAuthenticationRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_request import (
            OpenAIComplianceIntegrationDataflowsRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_request import (
            OpenAIComplianceIntegrationAccountSettingsRequest,
        )

        return {
            "authentication": (OpenAIComplianceIntegrationAccountAuthenticationRequest,),
            "dataflows": (OpenAIComplianceIntegrationDataflowsRequest,),
            "name": (str,),
            "settings": (OpenAIComplianceIntegrationAccountSettingsRequest,),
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
            OpenAIComplianceIntegrationAccountAuthenticationRequest,
            OpenAIComplianceIntegrationAccountBearerTokenAuthRequest,
        ],
        name: str,
        settings: OpenAIComplianceIntegrationAccountSettingsRequest,
        dataflows: Union[OpenAIComplianceIntegrationDataflowsRequest, UnsetType] = unset,
        **kwargs,
    ):
        """
        Writable attributes used to create an OpenAI Compliance integration account.

        :param authentication: Authentication for creating the OpenAI Compliance integration account. Exactly one method is set.
        :type authentication: OpenAIComplianceIntegrationAccountAuthenticationRequest

        :param dataflows: Data Datadog collects from OpenAI Compliance, keyed by dataflow ID. Each dataflow turns on a distinct type of collection. Set ``enabled`` to start or stop a dataflow. Every dataflow defaults to ``false`` when the account is created. On update, omitted fields keep their current values. Every dataflow requires a ChatGPT Enterprise or Edu workspace. If the workspace's Compliance API IP allowlist has entries, it must include the Datadog Webhooks IP ranges. If you enable a dataflow without these, Datadog stores the setting but collects no data. Logs older than 18 hours are not imported.
        :type dataflows: OpenAIComplianceIntegrationDataflowsRequest, optional

        :param name: Human-readable name of the OpenAI Compliance integration account.
        :type name: str

        :param settings: Settings for creating the OpenAI Compliance integration account.
        :type settings: OpenAIComplianceIntegrationAccountSettingsRequest
        """
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        super().__init__(kwargs)

        self_.authentication = authentication
        self_.name = name
        self_.settings = settings
