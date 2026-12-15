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
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_response import (
        OpenAIAuditLogsIntegrationAccountAuthenticationResponse,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_response import (
        OpenAIAuditLogsIntegrationDataflowsResponse,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_response import (
        OpenAIAuditLogsIntegrationAccountBearerTokenAuthResponse,
    )


class OpenAIAuditLogsIntegrationAccountResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_response import (
            OpenAIAuditLogsIntegrationAccountAuthenticationResponse,
        )
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_response import (
            OpenAIAuditLogsIntegrationDataflowsResponse,
        )

        return {
            "authentication": (OpenAIAuditLogsIntegrationAccountAuthenticationResponse,),
            "dataflows": (OpenAIAuditLogsIntegrationDataflowsResponse,),
            "name": (str,),
        }

    attribute_map = {
        "authentication": "authentication",
        "dataflows": "dataflows",
        "name": "name",
    }

    def __init__(
        self_,
        name: str,
        authentication: Union[
            OpenAIAuditLogsIntegrationAccountAuthenticationResponse,
            OpenAIAuditLogsIntegrationAccountBearerTokenAuthResponse,
            UnsetType,
        ] = unset,
        dataflows: Union[OpenAIAuditLogsIntegrationDataflowsResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an OpenAI Audit Logs integration account returned in responses.

        :param authentication: Authentication configured on the OpenAI Audit Logs integration account.
        :type authentication: OpenAIAuditLogsIntegrationAccountAuthenticationResponse, optional

        :param dataflows: Data Datadog collects from OpenAI Audit Logs, keyed by dataflow ID.
        :type dataflows: OpenAIAuditLogsIntegrationDataflowsResponse, optional

        :param name: Human-readable name of the OpenAI Audit Logs integration account.
        :type name: str
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        super().__init__(kwargs)

        self_.name = name
