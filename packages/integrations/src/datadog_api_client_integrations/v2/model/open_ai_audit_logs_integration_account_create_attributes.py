# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_request import (
        OpenAIAuditLogsIntegrationAccountAuthenticationRequest,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_request import (
        OpenAIAuditLogsIntegrationDataflowsRequest,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_request import (
        OpenAIAuditLogsIntegrationAccountBearerTokenAuthRequest,
    )


class OpenAIAuditLogsIntegrationAccountCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_request import (
            OpenAIAuditLogsIntegrationAccountAuthenticationRequest,
        )
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_request import (
            OpenAIAuditLogsIntegrationDataflowsRequest,
        )

        return {
            "authentication": (OpenAIAuditLogsIntegrationAccountAuthenticationRequest,),
            "dataflows": (OpenAIAuditLogsIntegrationDataflowsRequest,),
            "name": (str,),
        }

    attribute_map = {
        "authentication": "authentication",
        "dataflows": "dataflows",
        "name": "name",
    }

    def __init__(
        self_,
        authentication: Union[
            OpenAIAuditLogsIntegrationAccountAuthenticationRequest,
            OpenAIAuditLogsIntegrationAccountBearerTokenAuthRequest,
        ],
        dataflows: OpenAIAuditLogsIntegrationDataflowsRequest,
        name: str,
        **kwargs,
    ):
        """
        Writable attributes used to create an OpenAI Audit Logs integration account.

        :param authentication: Authentication for creating the OpenAI Audit Logs integration account. Exactly one method is set.
        :type authentication: OpenAIAuditLogsIntegrationAccountAuthenticationRequest

        :param dataflows: Data Datadog collects from OpenAI Audit Logs, keyed by dataflow ID. Set ``enabled`` to start or stop a dataflow. Creating an account requires ``openai-audit-logs`` with ``enabled`` set explicitly. On update, omitted fields keep their current values. Every dataflow requires audit logging to be enabled in your OpenAI organization. If you enable a dataflow without it, Datadog stores the setting but collects no data.
        :type dataflows: OpenAIAuditLogsIntegrationDataflowsRequest

        :param name: Human-readable name of the OpenAI Audit Logs integration account.
        :type name: str
        """
        super().__init__(kwargs)

        self_.authentication = authentication
        self_.dataflows = dataflows
        self_.name = name
