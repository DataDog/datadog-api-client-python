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
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_response import (
        OpenAIComplianceIntegrationAccountAuthenticationResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_response import (
        OpenAIComplianceIntegrationDataflowsResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_response import (
        OpenAIComplianceIntegrationAccountSettingsResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_integration_account_bearer_token_auth_response import (
        OpenAIComplianceIntegrationAccountBearerTokenAuthResponse,
    )


class OpenAIComplianceIntegrationAccountResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_authentication_response import (
            OpenAIComplianceIntegrationAccountAuthenticationResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_dataflows_response import (
            OpenAIComplianceIntegrationDataflowsResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_integration_account_settings_response import (
            OpenAIComplianceIntegrationAccountSettingsResponse,
        )

        return {
            "authentication": (OpenAIComplianceIntegrationAccountAuthenticationResponse,),
            "dataflows": (OpenAIComplianceIntegrationDataflowsResponse,),
            "name": (str,),
            "settings": (OpenAIComplianceIntegrationAccountSettingsResponse,),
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
        settings: OpenAIComplianceIntegrationAccountSettingsResponse,
        authentication: Union[
            OpenAIComplianceIntegrationAccountAuthenticationResponse,
            OpenAIComplianceIntegrationAccountBearerTokenAuthResponse,
            UnsetType,
        ] = unset,
        dataflows: Union[OpenAIComplianceIntegrationDataflowsResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an OpenAI Compliance integration account returned in responses.

        :param authentication: Authentication configured on the OpenAI Compliance integration account.
        :type authentication: OpenAIComplianceIntegrationAccountAuthenticationResponse, optional

        :param dataflows: Data Datadog collects from OpenAI Compliance, keyed by dataflow ID.
        :type dataflows: OpenAIComplianceIntegrationDataflowsResponse, optional

        :param name: Human-readable name of the OpenAI Compliance integration account.
        :type name: str

        :param settings: Settings configured on the OpenAI Compliance integration account.
        :type settings: OpenAIComplianceIntegrationAccountSettingsResponse
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        super().__init__(kwargs)

        self_.name = name
        self_.settings = settings
