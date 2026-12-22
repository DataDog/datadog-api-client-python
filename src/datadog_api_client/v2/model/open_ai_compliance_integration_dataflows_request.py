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
    from datadog_api_client.v2.model.open_ai_compliance_agent_console_integration_dataflow_request import (
        OpenAIComplianceAgentConsoleIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_app_auth_logs_integration_dataflow_request import (
        OpenAIComplianceAppAuthLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_app_logs_integration_dataflow_request import (
        OpenAIComplianceAppLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_audit_logs_integration_dataflow_request import (
        OpenAIComplianceAuditLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_auth_logs_integration_dataflow_request import (
        OpenAIComplianceAuthLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_codex_logs_integration_dataflow_request import (
        OpenAIComplianceCodexLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_codex_security_logs_integration_dataflow_request import (
        OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest,
    )
    from datadog_api_client.v2.model.open_ai_compliance_conversation_messages_integration_dataflow_request import (
        OpenAIComplianceConversationMessagesIntegrationDataflowRequest,
    )


class OpenAIComplianceIntegrationDataflowsRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.open_ai_compliance_agent_console_integration_dataflow_request import (
            OpenAIComplianceAgentConsoleIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_app_auth_logs_integration_dataflow_request import (
            OpenAIComplianceAppAuthLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_app_logs_integration_dataflow_request import (
            OpenAIComplianceAppLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_audit_logs_integration_dataflow_request import (
            OpenAIComplianceAuditLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_auth_logs_integration_dataflow_request import (
            OpenAIComplianceAuthLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_codex_logs_integration_dataflow_request import (
            OpenAIComplianceCodexLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_codex_security_logs_integration_dataflow_request import (
            OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest,
        )
        from datadog_api_client.v2.model.open_ai_compliance_conversation_messages_integration_dataflow_request import (
            OpenAIComplianceConversationMessagesIntegrationDataflowRequest,
        )

        return {
            "openai_compliance_agent_console": (OpenAIComplianceAgentConsoleIntegrationDataflowRequest,),
            "openai_compliance_app_auth_logs": (OpenAIComplianceAppAuthLogsIntegrationDataflowRequest,),
            "openai_compliance_app_logs": (OpenAIComplianceAppLogsIntegrationDataflowRequest,),
            "openai_compliance_audit_logs": (OpenAIComplianceAuditLogsIntegrationDataflowRequest,),
            "openai_compliance_auth_logs": (OpenAIComplianceAuthLogsIntegrationDataflowRequest,),
            "openai_compliance_codex_logs": (OpenAIComplianceCodexLogsIntegrationDataflowRequest,),
            "openai_compliance_codex_security_logs": (OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest,),
            "openai_compliance_conversation_messages": (
                OpenAIComplianceConversationMessagesIntegrationDataflowRequest,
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
            OpenAIComplianceAgentConsoleIntegrationDataflowRequest, UnsetType
        ] = unset,
        openai_compliance_app_auth_logs: Union[
            OpenAIComplianceAppAuthLogsIntegrationDataflowRequest, UnsetType
        ] = unset,
        openai_compliance_app_logs: Union[OpenAIComplianceAppLogsIntegrationDataflowRequest, UnsetType] = unset,
        openai_compliance_audit_logs: Union[OpenAIComplianceAuditLogsIntegrationDataflowRequest, UnsetType] = unset,
        openai_compliance_auth_logs: Union[OpenAIComplianceAuthLogsIntegrationDataflowRequest, UnsetType] = unset,
        openai_compliance_codex_logs: Union[OpenAIComplianceCodexLogsIntegrationDataflowRequest, UnsetType] = unset,
        openai_compliance_codex_security_logs: Union[
            OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest, UnsetType
        ] = unset,
        openai_compliance_conversation_messages: Union[
            OpenAIComplianceConversationMessagesIntegrationDataflowRequest, UnsetType
        ] = unset,
        **kwargs,
    ):
        """
        Data Datadog collects from OpenAI Compliance, keyed by dataflow ID. Each dataflow turns on a distinct type of collection. Set ``enabled`` to start or stop a dataflow. Every dataflow defaults to ``false`` when the account is created. On update, omitted fields keep their current values. Every dataflow requires a ChatGPT Enterprise or Edu workspace. If the workspace's Compliance API IP allowlist has entries, it must include the Datadog Webhooks IP ranges. If you enable a dataflow without these, Datadog stores the setting but collects no data. Logs older than 18 hours are not imported.

        :param openai_compliance_agent_console: ChatGPT conversation messages, shown in Agent Console. Requires the ``chatgpt.enterprise.compliance_logs_platform.conversation_message.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_agent_console: OpenAIComplianceAgentConsoleIntegrationDataflowRequest, optional

        :param openai_compliance_app_auth_logs: Connector linking and unlinking activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.app_auth_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_app_auth_logs: OpenAIComplianceAppAuthLogsIntegrationDataflowRequest, optional

        :param openai_compliance_app_logs: Requests and responses for apps used in ChatGPT, such as MCP connectors, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.app_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_app_logs: OpenAIComplianceAppLogsIntegrationDataflowRequest, optional

        :param openai_compliance_audit_logs: Workspace administration and configuration activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.audit_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_audit_logs: OpenAIComplianceAuditLogsIntegrationDataflowRequest, optional

        :param openai_compliance_auth_logs: User sign-in and authentication activity, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.auth_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_auth_logs: OpenAIComplianceAuthLogsIntegrationDataflowRequest, optional

        :param openai_compliance_codex_logs: Codex activity, including prompts, model responses, and tool and MCP calls, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Logs appear only when the corresponding activity occurs in the workspace. Requires the ``chatgpt.enterprise.compliance_logs_platform.codex_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_codex_logs: OpenAIComplianceCodexLogsIntegrationDataflowRequest, optional

        :param openai_compliance_codex_security_logs: Findings from Codex code scanning, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Produces data only for workspaces that run Codex code scanning. Requires the ``chatgpt.enterprise.compliance_logs_platform.codex_security_log.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_codex_security_logs: OpenAIComplianceCodexSecurityLogsIntegrationDataflowRequest, optional

        :param openai_compliance_conversation_messages: User and assistant messages in ChatGPT conversations, including message content, collected into `Log Management <https://docs.datadoghq.com/logs/>`_ with the source ``openai-compliance``. Requires the ``chatgpt.enterprise.compliance_logs_platform.conversation_message.read`` scope on the API key. Without it, this dataflow collects no data.
        :type openai_compliance_conversation_messages: OpenAIComplianceConversationMessagesIntegrationDataflowRequest, optional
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
