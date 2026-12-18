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
    from datadog_api_client.v2.model.open_ai_compliance_agent_console_integration_dataflow_response import (
        OpenAIComplianceAgentConsoleIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_app_auth_logs_integration_dataflow_response import (
        OpenAIComplianceAppAuthLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_app_logs_integration_dataflow_response import (
        OpenAIComplianceAppLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_audit_logs_integration_dataflow_response import (
        OpenAIComplianceAuditLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_auth_logs_integration_dataflow_response import (
        OpenAIComplianceAuthLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_codex_logs_integration_dataflow_response import (
        OpenAIComplianceCodexLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_codex_security_logs_integration_dataflow_response import (
        OpenAIComplianceCodexSecurityLogsIntegrationDataflowResponse,
    )
    from datadog_api_client.v2.model.open_ai_compliance_conversation_messages_integration_dataflow_response import (
        OpenAIComplianceConversationMessagesIntegrationDataflowResponse,
    )


class OpenAIComplianceIntegrationDataflowsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_agent_console_integration_dataflow_response import (
            OpenAIComplianceAgentConsoleIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_app_auth_logs_integration_dataflow_response import (
            OpenAIComplianceAppAuthLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_app_logs_integration_dataflow_response import (
            OpenAIComplianceAppLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_audit_logs_integration_dataflow_response import (
            OpenAIComplianceAuditLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_auth_logs_integration_dataflow_response import (
            OpenAIComplianceAuthLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_codex_logs_integration_dataflow_response import (
            OpenAIComplianceCodexLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_codex_security_logs_integration_dataflow_response import (
            OpenAIComplianceCodexSecurityLogsIntegrationDataflowResponse,
        )
        from datadog_api_client.v2.model.open_ai_compliance_conversation_messages_integration_dataflow_response import (
            OpenAIComplianceConversationMessagesIntegrationDataflowResponse,
        )

        return {
            "openai_compliance_agent_console": (OpenAIComplianceAgentConsoleIntegrationDataflowResponse,),
            "openai_compliance_app_auth_logs": (OpenAIComplianceAppAuthLogsIntegrationDataflowResponse,),
            "openai_compliance_app_logs": (OpenAIComplianceAppLogsIntegrationDataflowResponse,),
            "openai_compliance_audit_logs": (OpenAIComplianceAuditLogsIntegrationDataflowResponse,),
            "openai_compliance_auth_logs": (OpenAIComplianceAuthLogsIntegrationDataflowResponse,),
            "openai_compliance_codex_logs": (OpenAIComplianceCodexLogsIntegrationDataflowResponse,),
            "openai_compliance_codex_security_logs": (OpenAIComplianceCodexSecurityLogsIntegrationDataflowResponse,),
            "openai_compliance_conversation_messages": (
                OpenAIComplianceConversationMessagesIntegrationDataflowResponse,
            ),
        }

    attribute_map = {
        "openai_compliance_agent_console": "openai-compliance-agent-console",
        "openai_compliance_app_auth_logs": "openai-compliance-app-auth-logs",
        "openai_compliance_app_logs": "openai-compliance-app-logs",
        "openai_compliance_audit_logs": "openai-compliance-audit-logs",
        "openai_compliance_auth_logs": "openai-compliance-auth-logs",
        "openai_compliance_codex_logs": "openai-compliance-codex-logs",
        "openai_compliance_codex_security_logs": "openai-compliance-codex-security-logs",
        "openai_compliance_conversation_messages": "openai-compliance-conversation-messages",
    }

    def __init__(
        self_,
        openai_compliance_agent_console: Union[
            OpenAIComplianceAgentConsoleIntegrationDataflowResponse, UnsetType
        ] = unset,
        openai_compliance_app_auth_logs: Union[
            OpenAIComplianceAppAuthLogsIntegrationDataflowResponse, UnsetType
        ] = unset,
        openai_compliance_app_logs: Union[OpenAIComplianceAppLogsIntegrationDataflowResponse, UnsetType] = unset,
        openai_compliance_audit_logs: Union[OpenAIComplianceAuditLogsIntegrationDataflowResponse, UnsetType] = unset,
        openai_compliance_auth_logs: Union[OpenAIComplianceAuthLogsIntegrationDataflowResponse, UnsetType] = unset,
        openai_compliance_codex_logs: Union[OpenAIComplianceCodexLogsIntegrationDataflowResponse, UnsetType] = unset,
        openai_compliance_codex_security_logs: Union[
            OpenAIComplianceCodexSecurityLogsIntegrationDataflowResponse, UnsetType
        ] = unset,
        openai_compliance_conversation_messages: Union[
            OpenAIComplianceConversationMessagesIntegrationDataflowResponse, UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Data Datadog collects from OpenAI Compliance, keyed by dataflow ID.

        :param openai_compliance_agent_console: ChatGPT conversation messages, shown in Agent Console. Requires the ``chatgpt.enterprise.compliance_logs_platform.conversation_message.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_agent_console: OpenAIComplianceAgentConsoleIntegrationDataflowResponse, optional

        :param openai_compliance_app_auth_logs: Connector linking and unlinking activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.app_auth_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_app_auth_logs: OpenAIComplianceAppAuthLogsIntegrationDataflowResponse, optional

        :param openai_compliance_app_logs: Requests and responses for apps used in ChatGPT, such as MCP connectors, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.app_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_app_logs: OpenAIComplianceAppLogsIntegrationDataflowResponse, optional

        :param openai_compliance_audit_logs: Workspace administration and configuration activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.audit_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_audit_logs: OpenAIComplianceAuditLogsIntegrationDataflowResponse, optional

        :param openai_compliance_auth_logs: User sign-in and authentication activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.auth_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_auth_logs: OpenAIComplianceAuthLogsIntegrationDataflowResponse, optional

        :param openai_compliance_codex_logs: Codex activity, including prompts, model responses, and tool and MCP calls, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.codex_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_codex_logs: OpenAIComplianceCodexLogsIntegrationDataflowResponse, optional

        :param openai_compliance_codex_security_logs: Findings from Codex code scanning, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Produces data only for workspaces that run Codex code scanning. Requires the ``chatgpt.enterprise.compliance_logs_platform.codex_security_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_codex_security_logs: OpenAIComplianceCodexSecurityLogsIntegrationDataflowResponse, optional

        :param openai_compliance_conversation_messages: User and assistant messages in ChatGPT conversations, including message content, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.conversation_message.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_conversation_messages: OpenAIComplianceConversationMessagesIntegrationDataflowResponse, optional
        """
        if openai_compliance_agent_console is not unset:
            kwargs["openai_compliance_agent_console"] = openai_compliance_agent_console
        if openai_compliance_app_auth_logs is not unset:
            kwargs["openai_compliance_app_auth_logs"] = openai_compliance_app_auth_logs
        if openai_compliance_app_logs is not unset:
            kwargs["openai_compliance_app_logs"] = openai_compliance_app_logs
        if openai_compliance_audit_logs is not unset:
            kwargs["openai_compliance_audit_logs"] = openai_compliance_audit_logs
        if openai_compliance_auth_logs is not unset:
            kwargs["openai_compliance_auth_logs"] = openai_compliance_auth_logs
        if openai_compliance_codex_logs is not unset:
            kwargs["openai_compliance_codex_logs"] = openai_compliance_codex_logs
        if openai_compliance_codex_security_logs is not unset:
            kwargs["openai_compliance_codex_security_logs"] = openai_compliance_codex_security_logs
        if openai_compliance_conversation_messages is not unset:
            kwargs["openai_compliance_conversation_messages"] = openai_compliance_conversation_messages
        super().__init__(kwargs)
