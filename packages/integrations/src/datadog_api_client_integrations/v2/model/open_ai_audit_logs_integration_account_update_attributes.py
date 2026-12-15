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
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_update import (
        OpenAIAuditLogsIntegrationAccountAuthenticationUpdate,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_request import (
        OpenAIAuditLogsIntegrationDataflowsRequest,
    )
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_bearer_token_auth_update import (
        OpenAIAuditLogsIntegrationAccountBearerTokenAuthUpdate,
    )


class OpenAIAuditLogsIntegrationAccountUpdateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_account_authentication_update import (
            OpenAIAuditLogsIntegrationAccountAuthenticationUpdate,
        )
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_integration_dataflows_request import (
            OpenAIAuditLogsIntegrationDataflowsRequest,
        )

        return {
            "authentication": (OpenAIAuditLogsIntegrationAccountAuthenticationUpdate,),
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
            OpenAIAuditLogsIntegrationAccountAuthenticationUpdate,
            OpenAIAuditLogsIntegrationAccountBearerTokenAuthUpdate,
            UnsetType,
        ] = unset,
        dataflows: Union[OpenAIAuditLogsIntegrationDataflowsRequest, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Writable attributes used to update an OpenAI Audit Logs integration account. Every field is optional. Only the provided fields are changed. When ``dataflows`` is provided, only the dataflow IDs in the request are modified.

        :param authentication: Authentication for updating the OpenAI Audit Logs integration account. Exactly one method is set.
        :type authentication: OpenAIAuditLogsIntegrationAccountAuthenticationUpdate, optional

        :param dataflows: Data Datadog collects from OpenAI Audit Logs, keyed by dataflow ID. Set ``enabled`` to start or stop a dataflow. Creating an account requires ``openai-audit-logs`` with ``enabled`` set explicitly. On update, omitted fields keep their current values. Every dataflow requires audit logging to be enabled in your OpenAI organization. If you enable a dataflow without it, Datadog stores the setting but collects no data.
        :type dataflows: OpenAIAuditLogsIntegrationDataflowsRequest, optional

        :param name: Human-readable name of the OpenAI Audit Logs integration account.
        :type name: str, optional
        """
        if authentication is not unset:
            kwargs["authentication"] = authentication
        if dataflows is not unset:
            kwargs["dataflows"] = dataflows
        if name is not unset:
            kwargs["name"] = name
        super().__init__(kwargs)
