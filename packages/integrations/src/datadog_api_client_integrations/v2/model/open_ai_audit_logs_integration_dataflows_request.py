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
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_request import (
        OpenAIAuditLogsAuditLogsIntegrationDataflowRequest,
    )


class OpenAIAuditLogsIntegrationDataflowsRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_request import (
            OpenAIAuditLogsAuditLogsIntegrationDataflowRequest,
        )

        return {
            "openai_audit_logs": (OpenAIAuditLogsAuditLogsIntegrationDataflowRequest,),
        }

    attribute_map = {
        "openai_audit_logs": "openai-audit-logs",
    }

    def __init__(self_, openai_audit_logs: OpenAIAuditLogsAuditLogsIntegrationDataflowRequest, **kwargs):
        """
        Data Datadog collects from OpenAI Audit Logs, keyed by dataflow ID. Set ``enabled`` to start or stop a dataflow. Creating an account requires ``openai-audit-logs`` with ``enabled`` set explicitly. On update, omitted fields keep their current values. Every dataflow requires audit logging to be enabled in your OpenAI organization. If you enable a dataflow without it, Datadog stores the setting but collects no data.

        :param openai_audit_logs: Audit logs from the OpenAI API Platform, covering API key, project, service account, user, invite, and login activity, along with role assignments, groups, SSO and SCIM, IP allowlist, certificate, and rate limit changes. Use them to investigate administrative activity in `Log Management <https://docs.datadoghq.com/logs/>`_ and build detections in `Cloud SIEM <https://docs.datadoghq.com/security/cloud_siem/>`_. Requires audit logging to be enabled in the OpenAI organization. Without it, this dataflow collects no data. Events older than 18 hours are not imported.
        :type openai_audit_logs: OpenAIAuditLogsAuditLogsIntegrationDataflowRequest
        """
        super().__init__(kwargs)

        self_.openai_audit_logs = openai_audit_logs
