# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class Trigger(ModelComposed):
    def __init__(self, **kwargs):
        """
        One of the triggers that can start the execution of a workflow.

        :param agent_trigger: Trigger a workflow from an agent via the MCP execute tool. Workflow can be executed from Bits Chat, Bits Agent Builder, Claude Code, Codex, Cursor, and any other coding agent using the Datadog MCP.
        :type agent_trigger: AgentTrigger

        :param start_step_names: Names of existing workflow steps that run first after a trigger fires.
        :type start_step_names: [str], optional

        :param api_trigger: Trigger a workflow from an API request. The workflow must be published.
        :type api_trigger: APITrigger

        :param app_trigger: Trigger a workflow from an App.
        :type app_trigger: dict

        :param case_trigger: Trigger a workflow from a Case. For automatic triggering a handle must be configured and the workflow must be published.
        :type case_trigger: CaseTrigger

        :param change_event_trigger: Trigger a workflow from a Change Event.
        :type change_event_trigger: dict

        :param database_monitoring_trigger: Trigger a workflow from Database Monitoring.
        :type database_monitoring_trigger: dict

        :param datastore_trigger: Trigger a workflow from a Datastore. For automatic triggering a handle must be configured and the workflow must be published.
        :type datastore_trigger: DatastoreTrigger

        :param dashboard_trigger: Trigger a workflow from a Dashboard.
        :type dashboard_trigger: dict

        :param form_trigger: Trigger a workflow from a Form.
        :type form_trigger: FormTrigger

        :param github_webhook_trigger: Trigger a workflow from a GitHub webhook. To trigger a workflow from GitHub, you must set a `webhookSecret`. In your GitHub Webhook Settings, set the Payload URL to "base_url"/api/v2/workflows/"workflow_id"/webhook?orgId="org_id", select application/json for the content type, and be highly recommend enabling SSL verification for security. The workflow must be published.
        :type github_webhook_trigger: GithubWebhookTrigger

        :param incident_created_trigger: Trigger a workflow when an incident is declared.
        :type incident_created_trigger: IncidentCreatedTrigger

        :param incident_impact_created_trigger: Trigger a workflow when an impact is created for an incident.
        :type incident_impact_created_trigger: IncidentImpactCreatedTrigger

        :param incident_impact_updated_trigger: Trigger a workflow when an impact is updated for an incident.
        :type incident_impact_updated_trigger: IncidentImpactUpdatedTrigger

        :param incident_postmortem_updated_trigger: Trigger a workflow when a postmortem is updated for an incident.
        :type incident_postmortem_updated_trigger: IncidentPostmortemUpdatedTrigger

        :param incident_responder_created_trigger: Trigger a workflow when a responder is created for an incident.
        :type incident_responder_created_trigger: IncidentResponderCreatedTrigger

        :param incident_saved_trigger: Trigger a workflow when an incident is declared or updated.
        :type incident_saved_trigger: IncidentSavedTrigger

        :param incident_schedule_trigger: Trigger a workflow on a schedule for an incident.
        :type incident_schedule_trigger: IncidentScheduleTrigger

        :param incident_trigger: Trigger a workflow from an incident. For automatic triggering a handle must be configured and the workflow must be published.
        :type incident_trigger: IncidentTrigger

        :param monitor_trigger: Trigger a workflow from a Monitor. For automatic triggering a handle must be configured and the workflow must be published.
        :type monitor_trigger: MonitorTrigger

        :param notebook_trigger: Trigger a workflow from a Notebook.
        :type notebook_trigger: dict

        :param on_call_shift_change_trigger: Trigger a workflow when an On-Call shift changes. The workflow must be published.
        :type on_call_shift_change_trigger: OnCallShiftChangeTrigger

        :param on_call_trigger: Trigger a workflow from an On-Call Page or On-Call Handover. For automatic triggering a handle must be configured and the workflow must be published.
        :type on_call_trigger: OnCallTrigger

        :param schedule_trigger: Trigger a workflow from a Schedule. The workflow must be published.
        :type schedule_trigger: ScheduleTrigger

        :param security_trigger: Trigger a workflow from a Security Signal or Finding. For automatic triggering a handle must be configured and the workflow must be published.
        :type security_trigger: SecurityTrigger

        :param self_service_trigger: Trigger a workflow from Self Service.
        :type self_service_trigger: dict

        :param slack_trigger: Trigger a workflow from Slack. The workflow must be published.
        :type slack_trigger: SlackTrigger

        :param software_catalog_trigger: Trigger a workflow from Software Catalog.
        :type software_catalog_trigger: dict

        :param workflow_trigger: Trigger a workflow from the Datadog UI. When present, this must be the workflow's only trigger.
        :type workflow_trigger: dict
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client_actions.v2.model.agent_trigger_wrapper import AgentTriggerWrapper
        from datadog_api_client_actions.v2.model.api_trigger_wrapper import APITriggerWrapper
        from datadog_api_client_actions.v2.model.app_trigger_wrapper import AppTriggerWrapper
        from datadog_api_client_actions.v2.model.case_trigger_wrapper import CaseTriggerWrapper
        from datadog_api_client_actions.v2.model.change_event_trigger_wrapper import ChangeEventTriggerWrapper
        from datadog_api_client_actions.v2.model.database_monitoring_trigger_wrapper import (
            DatabaseMonitoringTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.datastore_trigger_wrapper import DatastoreTriggerWrapper
        from datadog_api_client_actions.v2.model.dashboard_trigger_wrapper import DashboardTriggerWrapper
        from datadog_api_client_actions.v2.model.form_trigger_wrapper import FormTriggerWrapper
        from datadog_api_client_actions.v2.model.github_webhook_trigger_wrapper import GithubWebhookTriggerWrapper
        from datadog_api_client_actions.v2.model.incident_created_trigger_wrapper import IncidentCreatedTriggerWrapper
        from datadog_api_client_actions.v2.model.incident_impact_created_trigger_wrapper import (
            IncidentImpactCreatedTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.incident_impact_updated_trigger_wrapper import (
            IncidentImpactUpdatedTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.incident_postmortem_updated_trigger_wrapper import (
            IncidentPostmortemUpdatedTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.incident_responder_created_trigger_wrapper import (
            IncidentResponderCreatedTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.incident_saved_trigger_wrapper import IncidentSavedTriggerWrapper
        from datadog_api_client_actions.v2.model.incident_schedule_trigger_wrapper import IncidentScheduleTriggerWrapper
        from datadog_api_client_actions.v2.model.incident_trigger_wrapper import IncidentTriggerWrapper
        from datadog_api_client_actions.v2.model.monitor_trigger_wrapper import MonitorTriggerWrapper
        from datadog_api_client_actions.v2.model.notebook_trigger_wrapper import NotebookTriggerWrapper
        from datadog_api_client_actions.v2.model.on_call_shift_change_trigger_wrapper import (
            OnCallShiftChangeTriggerWrapper,
        )
        from datadog_api_client_actions.v2.model.on_call_trigger_wrapper import OnCallTriggerWrapper
        from datadog_api_client_actions.v2.model.schedule_trigger_wrapper import ScheduleTriggerWrapper
        from datadog_api_client_actions.v2.model.security_trigger_wrapper import SecurityTriggerWrapper
        from datadog_api_client_actions.v2.model.self_service_trigger_wrapper import SelfServiceTriggerWrapper
        from datadog_api_client_actions.v2.model.slack_trigger_wrapper import SlackTriggerWrapper
        from datadog_api_client_actions.v2.model.software_catalog_trigger_wrapper import SoftwareCatalogTriggerWrapper
        from datadog_api_client_actions.v2.model.workflow_trigger_wrapper import WorkflowTriggerWrapper

        return {
            "oneOf": [
                AgentTriggerWrapper,
                APITriggerWrapper,
                AppTriggerWrapper,
                CaseTriggerWrapper,
                ChangeEventTriggerWrapper,
                DatabaseMonitoringTriggerWrapper,
                DatastoreTriggerWrapper,
                DashboardTriggerWrapper,
                FormTriggerWrapper,
                GithubWebhookTriggerWrapper,
                IncidentCreatedTriggerWrapper,
                IncidentImpactCreatedTriggerWrapper,
                IncidentImpactUpdatedTriggerWrapper,
                IncidentPostmortemUpdatedTriggerWrapper,
                IncidentResponderCreatedTriggerWrapper,
                IncidentSavedTriggerWrapper,
                IncidentScheduleTriggerWrapper,
                IncidentTriggerWrapper,
                MonitorTriggerWrapper,
                NotebookTriggerWrapper,
                OnCallShiftChangeTriggerWrapper,
                OnCallTriggerWrapper,
                ScheduleTriggerWrapper,
                SecurityTriggerWrapper,
                SelfServiceTriggerWrapper,
                SlackTriggerWrapper,
                SoftwareCatalogTriggerWrapper,
                WorkflowTriggerWrapper,
            ],
        }
