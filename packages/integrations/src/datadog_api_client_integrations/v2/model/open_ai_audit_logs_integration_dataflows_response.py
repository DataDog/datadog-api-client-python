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
    from datadog_api_client_integrations.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_response import (
        OpenAIAuditLogsAuditLogsIntegrationDataflowResponse,
    )


class OpenAIAuditLogsIntegrationDataflowsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.open_ai_audit_logs_audit_logs_integration_dataflow_response import (
            OpenAIAuditLogsAuditLogsIntegrationDataflowResponse,
        )

        return {
            "openai_audit_logs": (OpenAIAuditLogsAuditLogsIntegrationDataflowResponse,),
        }

    attribute_map = {
        "openai_audit_logs": "openai-audit-logs",
    }

    def __init__(
        self_,
        openai_audit_logs: Union[OpenAIAuditLogsAuditLogsIntegrationDataflowResponse, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data Datadog collects from OpenAI Audit Logs, keyed by dataflow ID.

        :param openai_audit_logs: Audit logs from the OpenAI API Platform, covering API key, project, service account, user, invite, and login activity, along with role assignments, groups, SSO and SCIM, IP allowlist, certificate, and rate limit changes. Use them to investigate administrative activity in `Log Management <https://docs.datadoghq.com/logs/>`_ and build detections in `Cloud SIEM <https://docs.datadoghq.com/security/cloud_siem/>`_. Requires audit logging to be enabled in the OpenAI organization. Without it, this dataflow collects no data.
        :type openai_audit_logs: OpenAIAuditLogsAuditLogsIntegrationDataflowResponse, optional
        """
        if openai_audit_logs is not unset:
            kwargs["openai_audit_logs"] = openai_audit_logs
        super().__init__(kwargs)
