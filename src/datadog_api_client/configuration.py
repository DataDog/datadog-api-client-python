# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.

import copy
import logging
import os
import urllib3  # type: ignore

from http import client as http_client
from datadog_api_client.exceptions import ApiValueError


JSON_SCHEMA_VALIDATION_KEYWORDS = {
    "multipleOf",
    "maximum",
    "exclusiveMaximum",
    "minimum",
    "exclusiveMinimum",
    "maxLength",
    "minLength",
    "pattern",
    "maxItems",
    "minItems",
}


class _UnstableOperations:
    def __init__(self, values):
        self.values = values

    def get(self, key, default=None):
        if key in self:
            return self[key]
        return default

    def __getitem__(self, key):
        if key in self.values:
            return self.values[key]
        for version in ("v1", "v2"):
            version_key = f"{version}.{key}"
            if version_key in self.values:
                return self.values[version_key]
        raise KeyError(f"Unknown unstable operation {key}")

    def __setitem__(self, key, value):
        if key in self.values:
            self.values[key] = value
        for version in ("v1", "v2"):
            version_key = f"{version}.{key}"
            if version_key in self.values:
                self.values[version_key] = value
                break
        else:
            raise KeyError(f"Unknown unstable operation {key}")

    def __contains__(self, key):
        if key in self.values:
            return True
        for version in ("v1", "v2"):
            version_key = f"{version}.{key}"
            if version_key in self.values:
                return True
        return False


class Configuration:
    """
    :param host: Base url.
    :param api_key: Dict to store API key(s).
        Each entry in the dict specifies an API key.
        The dict key is the name of the security scheme in the OAS specification.
        The dict value is the API key secret.
    :param api_key_prefix: Dict to store API prefix (e.g. Bearer).
        The dict key is the name of the security scheme in the OAS specification.
        The dict value is an API key prefix when generating the auth data.
    :param username: Username for HTTP basic authentication.
    :param password: Password for HTTP basic authentication.
    :param discard_unknown_keys: Boolean value indicating whether to discard
        unknown properties. A server may send a response that includes additional
        properties that are not known by the client in the following scenarios:

            1. The OpenAPI document is incomplete, i.e. it does not match the server
               implementation.
            2. The client was generated using an older version of the OpenAPI document
               and the server has been upgraded since then.

        If a schema in the OpenAPI document defines the additionalProperties
        attribute, then all undeclared properties received by the server are injected
        into the additional properties map. In that case, there are undeclared
        properties, and nothing to discard.
    :param disabled_client_side_validations: Comma-separated list of
        JSON schema validation keywords to disable JSON schema structural validation
        rules. The following keywords may be specified: multipleOf, maximum,
        exclusiveMaximum, minimum, exclusiveMinimum, maxLength, minLength, pattern,
        maxItems, minItems.
        By default, the validation is performed for data generated locally by the client
        and data received from the server, independent of any validation performed by
        the server side. If the input data does not satisfy the JSON schema validation
        rules specified in the OpenAPI document, an exception is raised.
        If disabled_client_side_validations is set, structural validation is
        disabled. This can be useful to troubleshoot data validation problem, such as
        when the OpenAPI document validation rules do not match the actual API data
        received by the server.
    :type disabled_client_side_validations: str
    :param server_index: Index to servers configuration.
    :param server_variables: Mapping with string values to replace variables in
        templated server configuration. The validation of enums is performed for
        variables with defined enum values before.
    :param server_operation_index: Mapping from operation ID to an index to
        server configuration.
    :param server_operation_variables: Mapping from operation ID to a mapping with
        string values to replace variables in templated server configuration.
        The validation of enums is performed for variables with defined enum values before.
    :param ssl_ca_cert: The path to a file of concatenated CA certificates
        in PEM format.
    :param compress: Boolean indicating whether encoded responses are accepted or not.
    :type compress: bool
    :param return_http_data_only: Response data without head status
        code and headers. Default is True.
    :type return_http_data_only: bool
    :param preload_content: If False, the urllib3.HTTPResponse object
        will be returned without reading/decoding response data.
        Default is True.
    :type preload_content: bool
    :param request_timeout: Timeout setting for this request. If one
        number is provided, it will be total request timeout. It can also be a
        pair (tuple) of (connection, read) timeouts.  Default is None.
    :type request_timeout: float/tuple
    :param check_input_type: Specifies if type checking should be done on
        the data sent to the server. Default is True.
    :type check_input_type: bool
    :param check_return_type: Specifies if type checking should be done
        on the data received from the server. Default is True.
    :type check_return_type: bool
    :param spec_property_naming: Whether names in properties are expected to respect the spec or use snake case.
    :type spec_property_naming: bool
    :param enable_retry: If set, the client will retry requests on backend errors (5xx status codes), and 429.
        On 429 if will use the returned headers to wait until the next requests, otherwise it will retry using
        the backoff factor.
    :type enable_retry: bool
    :param retry_backoff_factor: Factor used to space out retried requests on backend errors.
    :type retry_backoff_factor: float
    :param max_retries: The maximum number of times a single request can be retried.
    :type max_retries: int
    :param retry_policy: Custom retry policy instance (e.g., urllib3.util.Retry). If provided, this overrides
        the default retry behavior and the enable_retry, retry_backoff_factor, and max_retries settings.
    :type retry_policy: urllib3.util.Retry
    :param delegated_auth_provider: The delegated authentication provider (e.g., 'aws' for AWS).
    :type delegated_auth_provider: str
    :param delegated_auth_org_uuid: The organization UUID for delegated authentication.
    :type delegated_auth_org_uuid: str
    :param is_iac: Set to True to indicate that requests made through this client originate from
        infrastructure-as-code or other automation tooling. When set, the client sends the
        ``X-Datadog-Managed-By: iac`` header on every request.
    :type is_iac: bool
    """

    def __init__(
        self,
        host=None,
        api_key=None,
        api_key_prefix=None,
        access_token=None,
        username=None,
        password=None,
        discard_unknown_keys=True,
        disabled_client_side_validations="",
        server_index=None,
        server_variables=None,
        server_operation_index=None,
        server_operation_variables=None,
        ssl_ca_cert=None,
        compress=True,
        return_http_data_only=True,
        preload_content=True,
        request_timeout=None,
        check_input_type=True,
        check_return_type=True,
        spec_property_naming=False,
        enable_retry=False,
        retry_backoff_factor=2,
        max_retries=3,
        retry_policy=None,
        delegated_auth_provider=None,
        delegated_auth_org_uuid=None,
        is_iac=False,
    ):
        """Constructor."""
        self._base_path = "https://api.datadoghq.com" if host is None else host
        self.server_index = 0 if server_index is None and host is None else server_index
        self.server_operation_index = server_operation_index or {}
        self.server_variables = server_variables or {}
        self.server_operation_variables = server_operation_variables or {}
        self.temp_folder_path = None

        # Authentication Settings
        self.access_token = access_token
        self.api_key = {}
        if api_key:
            self.api_key = api_key

        self.api_key_prefix = {}
        if api_key_prefix:
            self.api_key_prefix = api_key_prefix

        self.refresh_api_key_hook = None
        self.username = username
        self.password = password
        self.discard_unknown_keys = discard_unknown_keys
        self.disabled_client_side_validations = disabled_client_side_validations
        self.logger = {}
        self.logger["package_logger"] = logging.getLogger("datadog_api_client")
        self.logger["urllib3_logger"] = logging.getLogger("urllib3")
        self.logger_format = "%(asctime)s %(levelname)s %(message)s"
        self.logger_stream_handler = None
        self.logger_file_handler = None
        self.logger_file = None
        self.debug = False

        self.verify_ssl = True
        self.ssl_ca_cert = ssl_ca_cert
        self.cert_file = None
        self.key_file = None
        self.assert_hostname = None

        self.proxy = None
        self.proxy_headers = None
        self.safe_chars_for_path_param = ""
        # Enable client side validation
        self.client_side_validation = True

        # Options to pass down to the underlying urllib3 socket
        self.socket_options = None

        # Will translate to a Accept-Encoding header
        self.compress = compress

        # Set to True to indicate that requests are made from infrastructure-as-code tooling.
        # Will translate to a X-Datadog-Managed-By header.
        self.is_iac = is_iac

        self.return_http_data_only = return_http_data_only
        self.preload_content = preload_content
        self.request_timeout = request_timeout
        self.check_input_type = check_input_type
        self.check_return_type = check_return_type
        self.spec_property_naming = spec_property_naming

        # Options for http retry
        self.enable_retry = enable_retry
        self.retry_backoff_factor = retry_backoff_factor
        self.max_retries = max_retries
        self.retry_policy = retry_policy

        # Keep track of unstable operations
        self.unstable_operations = _UnstableOperations(
            {
                "v2.create_fleet_config_policy_v2": False,
                "v2.create_fleet_schedule": False,
                "v2.delete_fleet_config_policy_v2": False,
                "v2.delete_fleet_schedule": False,
                "v2.get_fleet_config_policy_v2": False,
                "v2.list_fleet_agent_tracers": False,
                "v2.list_fleet_config_policies_v2": False,
                "v2.list_fleet_tracers": False,
                "v2.trigger_fleet_schedule": False,
                "v2.update_fleet_config_policy_v2": False,
                "v2.update_fleet_schedule": False,
                "v2.evaluate_ai_guard_request": False,
                "v2.create_annotation": False,
                "v2.delete_annotation": False,
                "v2.get_page_annotations": False,
                "v2.list_annotations": False,
                "v2.update_annotation": False,
                "v2.anonymize_users": False,
                "v2.validate": False,
                "v2.create_open_api": False,
                "v2.delete_open_api": False,
                "v2.get_open_api": False,
                "v2.list_apis": False,
                "v2.update_open_api": False,
                "v2.bulk_create_ai_gateway_models": False,
                "v2.create_ai_gateway_budget": False,
                "v2.create_ai_gateway_data_capture_override": False,
                "v2.create_ai_gateway_model": False,
                "v2.create_ai_gateway_model_group": False,
                "v2.create_ai_gateway_provider": False,
                "v2.create_ai_gateway_rate_limit": False,
                "v2.create_ai_gateway_routing_rule": False,
                "v2.delete_ai_gateway_budget": False,
                "v2.delete_ai_gateway_data_capture_override": False,
                "v2.delete_ai_gateway_model": False,
                "v2.delete_ai_gateway_model_by_canonical": False,
                "v2.delete_ai_gateway_model_group": False,
                "v2.delete_ai_gateway_model_pricing": False,
                "v2.delete_ai_gateway_model_pricing_by_canonical": False,
                "v2.delete_ai_gateway_policy": False,
                "v2.delete_ai_gateway_provider": False,
                "v2.delete_ai_gateway_rate_limit": False,
                "v2.delete_ai_gateway_routing_rule": False,
                "v2.get_ai_gateway_budget": False,
                "v2.get_ai_gateway_budget_current_period": False,
                "v2.get_ai_gateway_budget_instances_summary": False,
                "v2.get_ai_gateway_data_capture_configuration": False,
                "v2.get_ai_gateway_governance": False,
                "v2.get_ai_gateway_model_group": False,
                "v2.get_ai_gateway_model_pricing": False,
                "v2.get_ai_gateway_model_pricing_by_canonical": False,
                "v2.get_ai_gateway_policy": False,
                "v2.get_ai_gateway_provider": False,
                "v2.get_ai_gateway_rate_limit": False,
                "v2.get_ai_gateway_rate_limit_instances_summary": False,
                "v2.get_ai_gateway_rate_limit_usage": False,
                "v2.get_ai_gateway_routing_rule": False,
                "v2.list_ai_gateway_budget_instance_dimensions": False,
                "v2.list_ai_gateway_budget_instances": False,
                "v2.list_ai_gateway_budgets": False,
                "v2.list_ai_gateway_model_groups": False,
                "v2.list_ai_gateway_models": False,
                "v2.list_ai_gateway_models_by_canonical": False,
                "v2.list_ai_gateway_policies": False,
                "v2.list_ai_gateway_provider_models": False,
                "v2.list_ai_gateway_providers": False,
                "v2.list_ai_gateway_rate_limit_instances": False,
                "v2.list_ai_gateway_rate_limit_instances_summaries": False,
                "v2.list_ai_gateway_rate_limits": False,
                "v2.list_ai_gateway_routing_rules": False,
                "v2.override_ai_gateway_budget_instance_capacity": False,
                "v2.reset_ai_gateway_budget_instance_spend": False,
                "v2.update_ai_gateway_budget": False,
                "v2.update_ai_gateway_data_capture_override": False,
                "v2.update_ai_gateway_governance": False,
                "v2.update_ai_gateway_model": False,
                "v2.update_ai_gateway_model_by_canonical": False,
                "v2.update_ai_gateway_model_group": False,
                "v2.update_ai_gateway_model_pricing": False,
                "v2.update_ai_gateway_model_pricing_by_canonical": False,
                "v2.update_ai_gateway_provider": False,
                "v2.update_ai_gateway_rate_limit": False,
                "v2.update_ai_gateway_routing_rule": False,
                "v2.upsert_ai_gateway_policy": False,
                "v2.create_cloud_integration_account": False,
                "v2.delete_cloud_integration_account": False,
                "v2.get_cloud_integration_account": False,
                "v2.get_cloud_integration_account_schema": False,
                "v2.list_cloud_integration_accounts": False,
                "v2.update_cloud_integration_account": False,
                "v2.activate_content_pack": False,
                "v2.activate_integration": False,
                "v2.batch_get_security_monitoring_dataset_dependencies": False,
                "v2.bulk_create_sample_log_generation_subscriptions": False,
                "v2.bulk_export_security_monitoring_terraform_resources": False,
                "v2.cancel_historical_job": False,
                "v2.cancel_security_monitoring_batch_migration": False,
                "v2.convert_job_result_to_signal": False,
                "v2.convert_security_monitoring_terraform_resource": False,
                "v2.create_io_c_triage_state": False,
                "v2.create_sample_log_generation_subscription": False,
                "v2.create_security_findings_automation_due_date_rule": False,
                "v2.create_security_findings_automation_inbox_rule": False,
                "v2.create_security_findings_automation_mute_rule": False,
                "v2.create_security_findings_automation_severity_modifier_rule": False,
                "v2.create_security_findings_automation_ticket_creation_rule": False,
                "v2.create_security_findings_notification_rule": False,
                "v2.create_security_monitoring_batch_migration": False,
                "v2.create_security_monitoring_batch_migration_resources": False,
                "v2.create_security_monitoring_dataset": False,
                "v2.create_security_monitoring_integration_config": False,
                "v2.create_static_analysis_ast": False,
                "v2.create_static_analysis_server_analysis": False,
                "v2.deactivate_content_pack": False,
                "v2.deactivate_integration": False,
                "v2.delete_historical_job": False,
                "v2.delete_sample_log_generation_subscription": False,
                "v2.delete_security_findings_automation_due_date_rule": False,
                "v2.delete_security_findings_automation_inbox_rule": False,
                "v2.delete_security_findings_automation_mute_rule": False,
                "v2.delete_security_findings_automation_severity_modifier_rule": False,
                "v2.delete_security_findings_automation_ticket_creation_rule": False,
                "v2.delete_security_findings_notification_rule": False,
                "v2.delete_security_monitoring_batch_migration": False,
                "v2.delete_security_monitoring_batch_migration_resources": False,
                "v2.delete_security_monitoring_dataset": False,
                "v2.delete_security_monitoring_integration_config": False,
                "v2.disable_security_findings_automation_default_inbox_rule": False,
                "v2.enable_security_findings_automation_default_inbox_rule": False,
                "v2.export_security_monitoring_terraform_resource": False,
                "v2.get_aws_identity_center_aws_accounts": False,
                "v2.get_content_packs_states": False,
                "v2.get_entity_context": False,
                "v2.get_entity_context_recently_updated": False,
                "v2.get_entra_id_azure_app_registrations": False,
                "v2.get_finding": False,
                "v2.get_historical_job": False,
                "v2.get_indicator_of_compromise": False,
                "v2.get_matching_signals": False,
                "v2.get_remediation_group": False,
                "v2.get_secrets_rules": False,
                "v2.get_security_findings_automation_default_inbox_rule": False,
                "v2.get_security_findings_automation_due_date_rule": False,
                "v2.get_security_findings_automation_inbox_rule": False,
                "v2.get_security_findings_automation_mute_rule": False,
                "v2.get_security_findings_automation_severity_modifier_rule": False,
                "v2.get_security_findings_automation_ticket_creation_rule": False,
                "v2.get_security_findings_notification_rule": False,
                "v2.get_security_monitoring_dataset": False,
                "v2.get_security_monitoring_dataset_by_version": False,
                "v2.get_security_monitoring_dataset_version_history": False,
                "v2.get_security_monitoring_histsignal": False,
                "v2.get_security_monitoring_histsignals_by_job_id": False,
                "v2.get_security_monitoring_integration_config": False,
                "v2.get_security_monitoring_rule_proposal": False,
                "v2.get_signal_entities": False,
                "v2.get_single_entity_context": False,
                "v2.get_static_analysis_default_rulesets": False,
                "v2.get_static_analysis_node_types": False,
                "v2.get_static_analysis_ruleset": False,
                "v2.get_static_analysis_tree_sitter_wasm": False,
                "v2.import_security_vulnerabilities": False,
                "v2.list_findings": False,
                "v2.list_historical_jobs": False,
                "v2.list_indicators_of_compromise": False,
                "v2.list_multiple_rulesets": False,
                "v2.list_sample_log_generation_subscriptions": False,
                "v2.list_scanned_assets_metadata": False,
                "v2.list_security_findings_automation_default_inbox_rules": False,
                "v2.list_security_findings_automation_due_date_rules": False,
                "v2.list_security_findings_automation_inbox_rules": False,
                "v2.list_security_findings_automation_mute_rules": False,
                "v2.list_security_findings_automation_severity_modifier_rules": False,
                "v2.list_security_findings_automation_ticket_creation_rules": False,
                "v2.list_security_findings_notification_rules": False,
                "v2.list_security_monitoring_batch_migration_resources": False,
                "v2.list_security_monitoring_batch_migrations": False,
                "v2.list_security_monitoring_datasets": False,
                "v2.list_security_monitoring_histsignals": False,
                "v2.list_security_monitoring_integration_configs": False,
                "v2.list_static_analysis_codegen_rulesets": False,
                "v2.list_vulnerabilities": False,
                "v2.list_vulnerable_assets": False,
                "v2.publish_security_monitoring_batch_migration": False,
                "v2.reorder_security_findings_automation_due_date_rules": False,
                "v2.reorder_security_findings_automation_inbox_rules": False,
                "v2.reorder_security_findings_automation_mute_rules": False,
                "v2.reorder_security_findings_automation_severity_modifier_rules": False,
                "v2.reorder_security_findings_automation_ticket_creation_rules": False,
                "v2.run_historical_job": False,
                "v2.search_remediation_groups": False,
                "v2.search_security_monitoring_histsignals": False,
                "v2.send_security_findings_notification_preview": False,
                "v2.start_security_monitoring_batch_migration": False,
                "v2.start_security_monitoring_rule_proposal": False,
                "v2.update_security_findings_automation_due_date_rule": False,
                "v2.update_security_findings_automation_inbox_rule": False,
                "v2.update_security_findings_automation_mute_rule": False,
                "v2.update_security_findings_automation_severity_modifier_rule": False,
                "v2.update_security_findings_automation_ticket_creation_rule": False,
                "v2.update_security_findings_notification_rule": False,
                "v2.update_security_monitoring_batch_migration": False,
                "v2.update_security_monitoring_batch_migration_resource": False,
                "v2.update_security_monitoring_dataset": False,
                "v2.update_security_monitoring_integration_config": False,
                "v2.validate_security_monitoring_integration_config": False,
                "v2.validate_security_monitoring_integration_credentials": False,
                "v2.get_rule_based_view": False,
                "v2.aggregate_cost_recommendations": False,
                "v2.create_unit_cost": False,
                "v2.delete_unit_cost": False,
                "v2.get_commitments_commitment_list": False,
                "v2.get_commitments_coverage_scalar": False,
                "v2.get_commitments_coverage_timeseries": False,
                "v2.get_commitments_on_demand_hotspots_scalar": False,
                "v2.get_commitments_savings_scalar": False,
                "v2.get_commitments_savings_timeseries": False,
                "v2.get_commitments_utilization_scalar": False,
                "v2.get_commitments_utilization_timeseries": False,
                "v2.get_cost_anomaly": False,
                "v2.get_cost_tag_metadata_currency": False,
                "v2.get_unit_cost": False,
                "v2.list_cost_anomalies": False,
                "v2.list_cost_tag_key_sources": False,
                "v2.list_cost_tag_metadata": False,
                "v2.list_cost_tag_metadata_metrics": False,
                "v2.list_cost_tag_metadata_months": False,
                "v2.list_cost_tag_metadata_orchestrators": False,
                "v2.list_unit_costs": False,
                "v2.search_cost_recommendations": False,
                "v2.update_unit_cost": False,
                "v2.create_quotas": False,
                "v2.create_temporary_grant_request": False,
                "v2.delete_pending_quota": False,
                "v2.delete_quota": False,
                "v2.delete_requested_temporary_grant": False,
                "v2.delete_temporary_grant_request": False,
                "v2.get_my_temporary_grant_request": False,
                "v2.get_quota": False,
                "v2.get_temporary_grant_request": False,
                "v2.list_my_temporary_grant_requests": False,
                "v2.list_quotas": False,
                "v2.list_temporary_grant_requests": False,
                "v2.update_quota": False,
                "v2.update_temporary_grant_request": False,
                "v2.create_ownership_feedback": False,
                "v2.get_ownership_evidence": False,
                "v2.get_ownership_inference": False,
                "v2.get_ownership_settings": False,
                "v2.get_ownership_untagged_findings": False,
                "v2.list_ownership_history": False,
                "v2.list_ownership_history_by_owner_type": False,
                "v2.list_ownership_inferences": False,
                "v2.post_ownership_settings": False,
                "v2.get_csm_agentless_host_facet_info": False,
                "v2.get_csm_unified_host_facet_info": False,
                "v2.list_csm_agentless_host_facets": False,
                "v2.list_csm_agentless_hosts": False,
                "v2.list_csm_unified_host_facets": False,
                "v2.list_csm_unified_hosts": False,
                "v2.list_shared_dashboards_by_dashboard_id": False,
                "v2.create_dashboard_secure_embed": False,
                "v2.delete_dashboard_secure_embed": False,
                "v2.get_dashboard_secure_embed": False,
                "v2.update_dashboard_secure_embed": False,
                "v2.get_dashboard_usage": False,
                "v2.list_dashboards_usage": False,
                "v2.get_data_observability_monitor_run_status": False,
                "v2.run_data_observability_monitor": False,
                "v2.create_dataset": False,
                "v2.delete_dataset": False,
                "v2.get_all_datasets": False,
                "v2.get_dataset": False,
                "v2.update_dataset": False,
                "v2.add_error_tracking_issue_team_owner": False,
                "v2.get_error_tracking_ingestion_summary": False,
                "v2.get_issue_impact": False,
                "v2.list_error_tracking_skip_reasons": False,
                "v2.remove_error_tracking_issue_team_owner": False,
                "v2.snooze_issue": False,
                "v2.get_eudm_device": False,
                "v2.get_eudm_devices": False,
                "v2.create_event_pipeline": False,
                "v2.delete_event_pipeline": False,
                "v2.get_event_pipeline": False,
                "v2.get_event_pipeline_order": False,
                "v2.list_event_pipelines": False,
                "v2.update_event_pipeline": False,
                "v2.update_event_pipeline_order": False,
                "v2.create_bandit": False,
                "v2.delete_bandit": False,
                "v2.get_bandit": False,
                "v2.get_bandit_results": False,
                "v2.get_bandit_traffic_summary": False,
                "v2.list_bandit_policies": False,
                "v2.list_bandits": False,
                "v2.patch_bandit": False,
                "v2.pause_bandit": False,
                "v2.refresh_bandit": False,
                "v2.resume_bandit": False,
                "v2.start_bandit": False,
                "v2.stop_bandit": False,
                "v2.clone_form": False,
                "v2.create_and_publish_form": False,
                "v2.create_form": False,
                "v2.delete_form": False,
                "v2.get_form": False,
                "v2.list_forms": False,
                "v2.publish_form": False,
                "v2.update_form": False,
                "v2.upsert_and_publish_form_version": False,
                "v2.upsert_form_version": False,
                "v2.update_org_saml_configurations": False,
                "v2.create_telemetry_quota": False,
                "v2.delete_telemetry_quota": False,
                "v2.get_governance_config": False,
                "v2.get_governance_control": False,
                "v2.get_governance_control_notification_settings": False,
                "v2.get_governance_detection": False,
                "v2.get_governance_notification_settings": False,
                "v2.get_telemetry_quota": False,
                "v2.list_governance_control_detections": False,
                "v2.list_governance_controls": False,
                "v2.list_governance_insights": False,
                "v2.list_telemetry_quotas": False,
                "v2.mitigate_governance_detections": False,
                "v2.update_governance_control": False,
                "v2.update_governance_control_notification_settings": False,
                "v2.update_governance_detection": False,
                "v2.update_governance_notification_settings": False,
                "v2.update_telemetry_quota": False,
                "v2.create_tag_rule": False,
                "v2.delete_tag_rule": False,
                "v2.get_tag_rule": False,
                "v2.get_tag_rule_score": False,
                "v2.list_tag_rules": False,
                "v2.update_tag_rule": False,
                "v2.cancel_gpu_benchmark_run": False,
                "v2.cancel_gpu_benchmark_sweep": False,
                "v2.compare_gpu_benchmark_run": False,
                "v2.compare_gpu_benchmark_sweep": False,
                "v2.complete_gpu_benchmark_dataset": False,
                "v2.create_gpu_benchmark": False,
                "v2.create_gpu_benchmark_dataset": False,
                "v2.create_gpu_benchmark_run": False,
                "v2.create_gpu_benchmark_sweep": False,
                "v2.declare_gpu_benchmark_run_endpoint_config": False,
                "v2.delete_gpu_benchmark": False,
                "v2.delete_gpu_benchmark_dataset": False,
                "v2.get_gpu_benchmark": False,
                "v2.get_gpu_benchmark_dataset": False,
                "v2.get_gpu_benchmark_run": False,
                "v2.get_gpu_benchmark_sweep": False,
                "v2.import_gpu_benchmark_run": False,
                "v2.list_gpu_benchmark_datasets": False,
                "v2.list_gpu_benchmark_runs": False,
                "v2.list_gpu_benchmarks": False,
                "v2.list_gpu_benchmark_sweeps": False,
                "v2.test_gpu_benchmark_connection": False,
                "v2.update_gpu_benchmark": False,
                "v2.upload_gpu_benchmark_dataset_part": False,
                "v2.create_hamr_org_connection": False,
                "v2.get_hamr_org_connection": False,
                "v2.delete_entity_integration_config": False,
                "v2.get_entity_integration_config": False,
                "v2.update_entity_integration_config": False,
                "v2.create_global_incident_handle": False,
                "v2.create_incident": False,
                "v2.create_incident_attachment": False,
                "v2.create_incident_configuration": False,
                "v2.create_incident_google_chat_configuration": False,
                "v2.create_incident_google_meet_configuration": False,
                "v2.create_incident_impact_field": False,
                "v2.create_incident_integration": False,
                "v2.create_incident_notification_rule": False,
                "v2.create_incident_notification_template": False,
                "v2.create_incident_postmortem_attachment": False,
                "v2.create_incident_postmortem_template": False,
                "v2.create_incident_responder": False,
                "v2.create_incident_rule": False,
                "v2.create_incident_service_now_record": False,
                "v2.create_incident_todo": False,
                "v2.create_incident_type": False,
                "v2.create_incident_user_defined_field": False,
                "v2.create_incident_user_defined_role": False,
                "v2.create_on_call_page_from_incident": False,
                "v2.create_page_from_incident": False,
                "v2.create_timestamp_override": False,
                "v2.delete_global_incident_handle": False,
                "v2.delete_incident": False,
                "v2.delete_incident_attachment": False,
                "v2.delete_incident_impact_field": False,
                "v2.delete_incident_integration": False,
                "v2.delete_incident_notification_rule": False,
                "v2.delete_incident_notification_template": False,
                "v2.delete_incident_postmortem_template": False,
                "v2.delete_incident_responder": False,
                "v2.delete_incident_rule": False,
                "v2.delete_incident_todo": False,
                "v2.delete_incident_type": False,
                "v2.delete_incident_user_defined_field": False,
                "v2.delete_incident_user_defined_role": False,
                "v2.delete_timestamp_override": False,
                "v2.get_global_incident_settings": False,
                "v2.get_incident": False,
                "v2.get_incident_ai_postmortem": False,
                "v2.get_incident_integration": False,
                "v2.get_incident_notification_rule": False,
                "v2.get_incident_notification_template": False,
                "v2.get_incident_postmortem_template": False,
                "v2.get_incident_responder": False,
                "v2.get_incident_rule": False,
                "v2.get_incident_todo": False,
                "v2.get_incident_type": False,
                "v2.get_incident_user_defined_field": False,
                "v2.get_incident_user_defined_role": False,
                "v2.get_org_settings_by_incident_type": False,
                "v2.import_incident": False,
                "v2.link_page_to_incident": False,
                "v2.list_global_incident_handles": False,
                "v2.list_incident_attachments": False,
                "v2.list_incident_impact_fields": False,
                "v2.list_incident_integrations": False,
                "v2.list_incident_notification_rules": False,
                "v2.list_incident_notification_templates": False,
                "v2.list_incident_postmortem_templates": False,
                "v2.list_incident_responders": False,
                "v2.list_incident_rules": False,
                "v2.list_incidents": False,
                "v2.list_incident_todos": False,
                "v2.list_incident_types": False,
                "v2.list_incident_user_defined_fields": False,
                "v2.list_incident_user_defined_roles": False,
                "v2.list_org_settings": False,
                "v2.list_timestamp_overrides": False,
                "v2.patch_incident_impact": False,
                "v2.search_incidents": False,
                "v2.update_global_incident_handle": False,
                "v2.update_global_incident_settings": False,
                "v2.update_incident": False,
                "v2.update_incident_attachment": False,
                "v2.update_incident_configuration": False,
                "v2.update_incident_google_chat_configuration": False,
                "v2.update_incident_google_meet_configuration": False,
                "v2.update_incident_impact_field": False,
                "v2.update_incident_integration": False,
                "v2.update_incident_notification_rule": False,
                "v2.update_incident_notification_template": False,
                "v2.update_incident_postmortem_template": False,
                "v2.update_incident_rule": False,
                "v2.update_incident_todo": False,
                "v2.update_incident_type": False,
                "v2.update_incident_user_defined_field": False,
                "v2.update_incident_user_defined_role": False,
                "v2.update_timestamp_override": False,
                "v2.create_anthropic_usage_and_costs_integration_account": False,
                "v2.delete_anthropic_usage_and_costs_integration_account": False,
                "v2.get_anthropic_usage_and_costs_integration_account": False,
                "v2.list_anthropic_usage_and_costs_integration_accounts": False,
                "v2.update_anthropic_usage_and_costs_integration_account": False,
                "v2.create_azure_open_ai_integration_account": False,
                "v2.delete_azure_open_ai_integration_account": False,
                "v2.get_azure_open_ai_integration_account": False,
                "v2.list_azure_open_ai_integration_accounts": False,
                "v2.update_azure_open_ai_integration_account": False,
                "v2.create_chat_gpt_enterprise_integration_account": False,
                "v2.delete_chat_gpt_enterprise_integration_account": False,
                "v2.get_chat_gpt_enterprise_integration_account": False,
                "v2.list_chat_gpt_enterprise_integration_accounts": False,
                "v2.update_chat_gpt_enterprise_integration_account": False,
                "v2.create_claude_compliance_integration_account": False,
                "v2.delete_claude_compliance_integration_account": False,
                "v2.get_claude_compliance_integration_account": False,
                "v2.list_claude_compliance_integration_accounts": False,
                "v2.update_claude_compliance_integration_account": False,
                "v2.create_core_weave_cloud_integration_account": False,
                "v2.delete_core_weave_cloud_integration_account": False,
                "v2.get_core_weave_cloud_integration_account": False,
                "v2.list_core_weave_cloud_integration_accounts": False,
                "v2.update_core_weave_cloud_integration_account": False,
                "v2.create_databricks_integration_account": False,
                "v2.delete_databricks_integration_account": False,
                "v2.get_databricks_integration_account": False,
                "v2.list_databricks_integration_accounts": False,
                "v2.update_databricks_integration_account": False,
                "v2.create_elastic_cloud_integration_account": False,
                "v2.delete_elastic_cloud_integration_account": False,
                "v2.get_elastic_cloud_integration_account": False,
                "v2.list_elastic_cloud_integration_accounts": False,
                "v2.update_elastic_cloud_integration_account": False,
                "v2.create_git_hub_costs_integration_account": False,
                "v2.delete_git_hub_costs_integration_account": False,
                "v2.get_git_hub_costs_integration_account": False,
                "v2.list_git_hub_costs_integration_accounts": False,
                "v2.update_git_hub_costs_integration_account": False,
                "v2.create_nebius_cloud_integration_account": False,
                "v2.delete_nebius_cloud_integration_account": False,
                "v2.get_nebius_cloud_integration_account": False,
                "v2.list_nebius_cloud_integration_accounts": False,
                "v2.update_nebius_cloud_integration_account": False,
                "v2.create_open_ai_audit_logs_integration_account": False,
                "v2.delete_open_ai_audit_logs_integration_account": False,
                "v2.get_open_ai_audit_logs_integration_account": False,
                "v2.list_open_ai_audit_logs_integration_accounts": False,
                "v2.update_open_ai_audit_logs_integration_account": False,
                "v2.create_open_ai_codex_integration_account": False,
                "v2.delete_open_ai_codex_integration_account": False,
                "v2.get_open_ai_codex_integration_account": False,
                "v2.list_open_ai_codex_integration_accounts": False,
                "v2.update_open_ai_codex_integration_account": False,
                "v2.create_open_ai_model_inference_integration_account": False,
                "v2.delete_open_ai_model_inference_integration_account": False,
                "v2.get_open_ai_model_inference_integration_account": False,
                "v2.list_open_ai_model_inference_integration_accounts": False,
                "v2.update_open_ai_model_inference_integration_account": False,
                "v2.create_open_ai_usage_and_costs_integration_account": False,
                "v2.delete_open_ai_usage_and_costs_integration_account": False,
                "v2.get_open_ai_usage_and_costs_integration_account": False,
                "v2.list_open_ai_usage_and_costs_integration_accounts": False,
                "v2.update_open_ai_usage_and_costs_integration_account": False,
                "v2.create_snowflake_integration_account": False,
                "v2.delete_snowflake_integration_account": False,
                "v2.get_snowflake_integration_account": False,
                "v2.list_snowflake_integration_accounts": False,
                "v2.update_snowflake_integration_account": False,
                "v2.create_temporal_cloud_open_metrics_integration_account": False,
                "v2.delete_temporal_cloud_open_metrics_integration_account": False,
                "v2.get_temporal_cloud_open_metrics_integration_account": False,
                "v2.list_temporal_cloud_open_metrics_integration_accounts": False,
                "v2.update_temporal_cloud_open_metrics_integration_account": False,
                "v2.create_twilio_integration_account": False,
                "v2.delete_twilio_integration_account": False,
                "v2.get_twilio_integration_account": False,
                "v2.list_twilio_integration_accounts": False,
                "v2.update_twilio_integration_account": False,
                "v2.create_aws_account_ccm_config": False,
                "v2.delete_aws_account_ccm_config": False,
                "v2.get_aws_account_ccm_config": False,
                "v2.get_aws_metric_name_filter_preview": False,
                "v2.preview_aws_metric_name_filter": False,
                "v2.update_aws_account_ccm_config": False,
                "v2.validate_awsccm_config": False,
                "v2.validate_aws_managed_policy": False,
                "v2.create_jira_issue_template": False,
                "v2.delete_jira_account": False,
                "v2.delete_jira_issue_template": False,
                "v2.get_jira_issue_template": False,
                "v2.list_jira_accounts": False,
                "v2.list_jira_issue_templates": False,
                "v2.update_jira_issue_template": False,
                "v2.get_cluster_autoscaling_periodic_recommendations": False,
                "v2.cancel_archive_search": False,
                "v2.create_archive_search": False,
                "v2.get_archive_search": False,
                "v2.list_archive_searches": False,
                "v2.rehydrate_archive_search": False,
                "v2.add_role_to_restriction_query": False,
                "v2.create_restriction_query": False,
                "v2.delete_restriction_query": False,
                "v2.get_restriction_query": False,
                "v2.get_role_restriction_query": False,
                "v2.list_restriction_queries": False,
                "v2.list_restriction_query_roles": False,
                "v2.list_user_restriction_queries": False,
                "v2.remove_role_from_restriction_query": False,
                "v2.replace_restriction_query": False,
                "v2.update_restriction_query": False,
                "v2.create_tag_aggregation_rule": False,
                "v2.create_tag_indexing_rule_exemption": False,
                "v2.delete_tag_aggregation_rule": False,
                "v2.delete_tag_indexing_rule_exemption": False,
                "v2.get_tag_aggregation_rule": False,
                "v2.get_tag_indexing_rule_exemption": False,
                "v2.list_metric_metadata": False,
                "v2.list_metric_tag_aggregation_estimates": False,
                "v2.list_tag_aggregation_rules": False,
                "v2.list_tag_indexing_rule_exemptions": False,
                "v2.update_tag_aggregation_rule": False,
                "v2.update_tag_indexing_rule_exemption": False,
                "v2.create_agent_filtering_rule": False,
                "v2.create_server_filtering_rule": False,
                "v2.delete_agent_filtering_rule": False,
                "v2.delete_server_filtering_rule": False,
                "v2.get_agent_filtering_rule": False,
                "v2.get_server_filtering_rule": False,
                "v2.list_agent_filtering_entries": False,
                "v2.list_agent_filtering_rules": False,
                "v2.list_filtering_rules": False,
                "v2.list_server_filtering_entries": False,
                "v2.list_server_filtering_rules": False,
                "v2.update_agent_filtering_rule": False,
                "v2.update_agent_filtering_rule_entries": False,
                "v2.update_server_filtering_rule": False,
                "v2.update_server_filtering_rule_entries": False,
                "v2.add_model_lab_project_owner": False,
                "v2.delete_model_lab_run": False,
                "v2.get_model_lab_artifact_content": False,
                "v2.get_model_lab_project": False,
                "v2.get_model_lab_run": False,
                "v2.list_model_lab_project_artifacts": False,
                "v2.list_model_lab_project_facet_keys": False,
                "v2.list_model_lab_project_facet_values": False,
                "v2.list_model_lab_projects": False,
                "v2.list_model_lab_run_artifacts": False,
                "v2.list_model_lab_run_facet_keys": False,
                "v2.list_model_lab_run_facet_values": False,
                "v2.list_model_lab_runs": False,
                "v2.pin_model_lab_run": False,
                "v2.remove_model_lab_project_owner": False,
                "v2.star_model_lab_project": False,
                "v2.unpin_model_lab_run": False,
                "v2.unstar_model_lab_project": False,
                "v2.update_model_lab_run": False,
                "v2.create_monitor_user_template": False,
                "v2.delete_monitor_user_template": False,
                "v2.get_monitor_user_template": False,
                "v2.list_monitor_user_templates": False,
                "v2.update_monitor_user_template": False,
                "v2.validate_existing_monitor_user_template": False,
                "v2.validate_monitor_user_template": False,
                "v2.delete_scopes_restriction": False,
                "v2.get_o_auth2_well_known_sites": False,
                "v2.get_oidc_discovery_document": False,
                "v2.get_scopes_restriction": False,
                "v2.register_o_auth_client": False,
                "v2.upsert_scopes_restriction": False,
                "v2.disable_customer_org": False,
                "v2.bulk_update_org_group_memberships": False,
                "v2.create_org_group": False,
                "v2.create_org_group_memberships": False,
                "v2.create_org_group_policy": False,
                "v2.create_org_group_policy_override": False,
                "v2.delete_org_group": False,
                "v2.delete_org_group_membership": False,
                "v2.delete_org_group_memberships": False,
                "v2.delete_org_group_policy": False,
                "v2.delete_org_group_policy_override": False,
                "v2.get_org_group": False,
                "v2.get_org_group_membership": False,
                "v2.get_org_group_policy": False,
                "v2.get_org_group_policy_override": False,
                "v2.list_org_group_memberships": False,
                "v2.list_org_group_policies": False,
                "v2.list_org_group_policy_configs": False,
                "v2.list_org_group_policy_overrides": False,
                "v2.list_org_group_policy_suggestions": False,
                "v2.list_org_groups": False,
                "v2.update_org_group": False,
                "v2.update_org_group_membership": False,
                "v2.update_org_group_policy": False,
                "v2.update_org_group_policy_override": False,
                "v2.list_role_templates": False,
                "v2.query_product_analytics_journey_funnel": False,
                "v2.query_product_analytics_journey_list": False,
                "v2.query_product_analytics_journey_scalar": False,
                "v2.query_product_analytics_journey_timeseries": False,
                "v2.query_product_analytics_list": False,
                "v2.query_product_analytics_retention_grid": False,
                "v2.query_product_analytics_retention_list": False,
                "v2.query_product_analytics_retention_scalar": False,
                "v2.query_product_analytics_retention_timeseries": False,
                "v2.query_product_analytics_sankey": False,
                "v2.create_connection": False,
                "v2.delete_connection": False,
                "v2.delete_user_profile": False,
                "v2.get_account_facet_info": False,
                "v2.get_mapping": False,
                "v2.get_user_facet_info": False,
                "v2.list_connections": False,
                "v2.query_accounts": False,
                "v2.query_event_filtered_users": False,
                "v2.query_users": False,
                "v2.update_connection": False,
                "v2.list_product_catalog_sk_us": False,
                "v2.get_pruned_trace_by_id": False,
                "v2.get_trace_by_id": False,
                "v2.create_application_security_data_scanner": False,
                "v2.delete_application_security_data_scanner": False,
                "v2.get_application_security_data_scanner": False,
                "v2.get_asm_service_by_name": False,
                "v2.list_application_security_data_scanners": False,
                "v2.update_application_security_data_scanner": False,
                "v2.get_rum_sdk_config": False,
                "v2.update_rum_sdk_config": False,
                "v2.create_report_schedule": False,
                "v2.patch_report_schedule": False,
                "v2.create_rum_config": False,
                "v2.get_rum_config": False,
                "v2.update_rum_config": False,
                "v2.query_aggregated_long_tasks": False,
                "v2.query_aggregated_waterfall": False,
                "v2.create_scorecard_outcomes_batch": False,
                "v2.get_entity_risk_contributors": False,
                "v2.get_entity_risk_score": False,
                "v2.list_entity_risk_scores": False,
                "v2.create_security_ia_c_custom_rule": False,
                "v2.delete_security_ia_c_custom_rule": False,
                "v2.get_security_ia_c_custom_rule": False,
                "v2.list_security_ia_c_custom_rule_revisions": False,
                "v2.list_security_ia_c_custom_rules": False,
                "v2.publish_security_ia_c_custom_rule": False,
                "v2.update_security_ia_c_custom_rule": False,
                "v2.validate_security_ia_c_custom_rule": False,
                "v2.add_stix_threat_intel": False,
                "v2.add_security_agent_outreach_policy_domain": False,
                "v2.count_security_agent_investigations": False,
                "v2.create_security_agent_investigation": False,
                "v2.create_security_agent_situational_knowledge": False,
                "v2.create_security_agent_skill": False,
                "v2.delete_security_agent_situational_knowledge": False,
                "v2.delete_security_agent_skill": False,
                "v2.get_security_agent_global_knowledge": False,
                "v2.get_security_agent_investigation": False,
                "v2.get_security_agent_outreach_policy": False,
                "v2.get_security_agent_situational_knowledge": False,
                "v2.get_security_agent_skill": False,
                "v2.list_security_agent_investigations": False,
                "v2.list_security_agent_situational_knowledge": False,
                "v2.list_security_agent_skills": False,
                "v2.remove_security_agent_outreach_policy_domain": False,
                "v2.update_security_agent_global_knowledge": False,
                "v2.update_security_agent_outreach_mode": False,
                "v2.update_security_agent_outreach_policy_rules": False,
                "v2.update_security_agent_situational_knowledge": False,
                "v2.update_security_agent_skill": False,
                "v2.create_slo_report_job": False,
                "v2.get_slo_report": False,
                "v2.get_slo_report_job_status": False,
                "v2.get_slo_status": False,
                "v2.create_snapshot": False,
                "v2.create_ai_custom_rule": False,
                "v2.create_ai_custom_rule_revision": False,
                "v2.create_ai_custom_ruleset": False,
                "v2.create_ai_memory_violation_result": False,
                "v2.create_custom_rule": False,
                "v2.create_custom_rule_revision": False,
                "v2.create_custom_ruleset": False,
                "v2.create_sca_resolve_vulnerable_symbols": False,
                "v2.create_sca_result": False,
                "v2.create_sca_scan": False,
                "v2.delete_ai_custom_rule": False,
                "v2.delete_ai_custom_ruleset": False,
                "v2.delete_ai_memory_violation_result": False,
                "v2.delete_custom_rule": False,
                "v2.delete_custom_ruleset": False,
                "v2.get_ai_custom_rule": False,
                "v2.get_ai_custom_rule_revision": False,
                "v2.get_ai_custom_ruleset": False,
                "v2.get_custom_rule": False,
                "v2.get_custom_rule_revision": False,
                "v2.get_custom_ruleset": False,
                "v2.get_sca_scan": False,
                "v2.list_ai_custom_rule_revisions": False,
                "v2.list_ai_custom_rulesets": False,
                "v2.list_ai_memory_violation_results": False,
                "v2.list_ai_prompts": False,
                "v2.list_custom_rule_revisions": False,
                "v2.list_custom_rulesets": False,
                "v2.list_sca_licenses": False,
                "v2.revert_custom_rule_revision": False,
                "v2.update_ai_custom_ruleset": False,
                "v2.update_custom_ruleset": False,
                "v2.add_member_team": False,
                "v2.list_member_teams": False,
                "v2.remove_member_team": False,
                "v2.create_timeseries_anomaly_investigation": False,
                "v2.create_web_integration_account": False,
                "v2.delete_web_integration_account": False,
                "v2.get_web_integration_account": False,
                "v2.list_web_integration_accounts": False,
                "v2.update_web_integration_account": False,
                "v2.create_aws_cloud_auth_intake_mapping": False,
                "v2.create_aws_cloud_auth_persona_mapping": False,
                "v2.create_git_hub_cloud_auth_intake_mapping": False,
                "v2.create_git_hub_cloud_auth_persona_mapping": False,
                "v2.create_oidc_cloud_auth_intake_mapping": False,
                "v2.create_oidc_cloud_auth_persona_mapping": False,
                "v2.create_oidc_cloud_auth_provider": False,
                "v2.create_terraform_cloud_auth_persona_mapping": False,
                "v2.delete_aws_cloud_auth_intake_mapping": False,
                "v2.delete_aws_cloud_auth_persona_mapping": False,
                "v2.delete_git_hub_cloud_auth_intake_mapping": False,
                "v2.delete_git_hub_cloud_auth_persona_mapping": False,
                "v2.delete_oidc_cloud_auth_intake_mapping": False,
                "v2.delete_oidc_cloud_auth_persona_mapping": False,
                "v2.delete_oidc_cloud_auth_provider": False,
                "v2.delete_terraform_cloud_auth_persona_mapping": False,
                "v2.get_aws_cloud_auth_intake_mapping": False,
                "v2.get_aws_cloud_auth_persona_mapping": False,
                "v2.get_git_hub_cloud_auth_intake_mapping": False,
                "v2.get_git_hub_cloud_auth_persona_mapping": False,
                "v2.get_oidc_cloud_auth_intake_mapping": False,
                "v2.get_oidc_cloud_auth_persona_mapping": False,
                "v2.get_oidc_cloud_auth_provider": False,
                "v2.get_terraform_cloud_auth_persona_mapping": False,
                "v2.list_aws_cloud_auth_intake_mappings": False,
                "v2.list_aws_cloud_auth_persona_mappings": False,
                "v2.list_git_hub_cloud_auth_intake_mappings": False,
                "v2.list_git_hub_cloud_auth_persona_mappings": False,
                "v2.list_oidc_cloud_auth_intake_mappings": False,
                "v2.list_oidc_cloud_auth_persona_mappings": False,
                "v2.list_oidc_cloud_auth_providers": False,
                "v2.list_terraform_cloud_auth_persona_mappings": False,
                "v2.update_aws_cloud_auth_intake_mapping": False,
            }
        )

        # Delegated token configuration
        self.delegated_token_config = None
        self.delegated_auth_provider = delegated_auth_provider
        self.delegated_auth_org_uuid = delegated_auth_org_uuid
        self._delegated_token_credentials = None

        # Load default values from environment
        if "DD_SITE" in os.environ:
            self.server_variables["site"] = os.environ["DD_SITE"]
        if "DD_API_KEY" in os.environ and not self.api_key.get("apiKeyAuth"):
            self.api_key["apiKeyAuth"] = os.environ["DD_API_KEY"]
        if "DD_APP_KEY" in os.environ and not self.api_key.get("appKeyAuth"):
            self.api_key["appKeyAuth"] = os.environ["DD_APP_KEY"]

    def __deepcopy__(self, memo):
        cls = self.__class__
        result = cls.__new__(cls)
        memo[id(self)] = result
        for k, v in self.__dict__.items():
            if k not in ("logger", "logger_file_handler"):
                setattr(result, k, copy.deepcopy(v, memo))
        # Shallow copy of loggers
        result.logger = copy.copy(self.logger)
        # Use setters to configure loggers
        result.logger_file = self.logger_file
        result.debug = self.debug
        return result

    def __setattr__(self, name, value):
        object.__setattr__(self, name, value)
        if name == "disabled_client_side_validations":
            s = set(filter(None, value.split(",")))
            for v in s:
                if v not in JSON_SCHEMA_VALIDATION_KEYWORDS:
                    raise ApiValueError("Invalid keyword: '{0}''".format(v))
            self._disabled_client_side_validations = s

    @property
    def logger_file(self):
        """The logger file.

        If the logger_file is None, then add stream handler and remove file
        handler. Otherwise, add file handler and remove stream handler.

        :return: The logger_file path.
        :rtype: str
        """
        return self._logger_file

    @logger_file.setter
    def logger_file(self, value):
        """The logger file.

        If the logger_file is None, then add stream handler and remove file
        handler. Otherwise, add file handler and remove stream handler.

        :param value: The logger_file path.
        :type value: str
        """
        self._logger_file = value
        if self._logger_file:
            # If set logging file,
            # then add file handler and remove stream handler.
            self.logger_file_handler = logging.FileHandler(self._logger_file)
            self.logger_file_handler.setFormatter(self.logger_formatter)
            for _, logger in self.logger.items():
                logger.addHandler(self.logger_file_handler)

    @property
    def debug(self):
        """Debug status.

        :return: The debug status, True or False.
        :rtype: bool
        """
        return self._debug

    @debug.setter
    def debug(self, value):
        """Debug status.

        :param value: The debug status, True or False.
        :type value: bool
        """
        self._debug = value
        if self._debug:
            # if debug status is True, turn on debug logging
            for _, logger in self.logger.items():
                logger.setLevel(logging.DEBUG)
            # turn on http_client debug
            http_client.HTTPConnection.debuglevel = 1
        else:
            # if debug status is False, turn off debug logging,
            # setting log level to default `logging.WARNING`
            for _, logger in self.logger.items():
                logger.setLevel(logging.WARNING)
            # turn off http_client debug
            http_client.HTTPConnection.debuglevel = 0

    @property
    def logger_format(self):
        """The logger format.

        The logger_formatter will be updated when sets logger_format.

        :return: The format string.
        :rtype: str
        """
        return self._logger_format

    @logger_format.setter
    def logger_format(self, value):
        """The logger format.

        The logger_formatter will be updated when sets logger_format.

        :param value: The format string.
        :type value: str
        """
        self._logger_format = value
        self.logger_formatter = logging.Formatter(self._logger_format)

    @property
    def retry_backoff_factor(self):
        """Retry backoff factor.

        :return: The backoff factor, float
        :rtype: float
        """
        return self._retry_backoff_factor

    @retry_backoff_factor.setter
    def retry_backoff_factor(self, value):
        """Retry backoff factor.

        :param value: The backoff factor used to calculate intervals between retry attempts
        :type value: float
        """
        if value < 2:
            raise ValueError("Retry backoff factor cannot be smaller than 2")
        self._retry_backoff_factor = value

    def get_api_key_with_prefix(self, identifier, alias=None):
        """Gets API key (with prefix if set).

        :param identifier: The identifier of apiKey.
        :param alias: The alternative identifier of apiKey.

        :return: The token for api key authentication.
        """
        if self.refresh_api_key_hook is not None:
            self.refresh_api_key_hook(self)
        key = self.api_key.get(identifier, self.api_key.get(alias) if alias is not None else None)
        if key:
            prefix = self.api_key_prefix.get(identifier)
            if prefix:
                return "%s %s" % (prefix, key)
            return key

    def get_basic_auth_token(self):
        """Gets HTTP basic authentication header (string).

        :return: The token for basic HTTP authentication.
        """
        username = ""
        if self.username is not None:
            username = self.username
        password = ""
        if self.password is not None:
            password = self.password
        return urllib3.util.make_headers(basic_auth=username + ":" + password).get("authorization")

    def get_host_settings(self):
        """Gets an array of host settings

        :return: An array of host settings
        """
        return [
            {
                "url": "https://{subdomain}.{site}",
                "description": "No description provided",
                "variables": {
                    "site": {
                        "description": "The regional site for Datadog customers.",
                        "default_value": "datadoghq.com",
                        "enum_values": [
                            "datadoghq.com",
                            "us3.datadoghq.com",
                            "us5.datadoghq.com",
                            "ap1.datadoghq.com",
                            "ap2.datadoghq.com",
                            "uk1.datadoghq.com",
                            "datadoghq.eu",
                            "ddog-gov.com",
                            "us2.ddog-gov.com",
                            "uk1.datadoghq.com",
                        ],
                    },
                    "subdomain": {
                        "description": "The subdomain where the API is deployed.",
                        "default_value": "api",
                    },
                },
            },
            {
                "url": "{protocol}://{name}",
                "description": "No description provided",
                "variables": {
                    "name": {
                        "description": "Full site DNS name.",
                        "default_value": "api.datadoghq.com",
                    },
                    "protocol": {
                        "description": "The protocol for accessing the API.",
                        "default_value": "https",
                    },
                },
            },
            {
                "url": "https://{subdomain}.{site}",
                "description": "No description provided",
                "variables": {
                    "site": {
                        "description": "Any Datadog deployment.",
                        "default_value": "datadoghq.com",
                    },
                    "subdomain": {
                        "description": "The subdomain where the API is deployed.",
                        "default_value": "api",
                    },
                },
            },
        ]

    def get_host_from_settings(self, index, variables=None, servers=None):
        """Gets host URL based on the index and variables.

        :param index: Array index of the host settings.
        :param variables: Hash of variable and the corresponding value.
        :param servers: An array of host settings or None.

        :return: URL based on host settings.
        """
        if index is None:
            return self._base_path

        variables = {} if variables is None else variables
        servers = self.get_host_settings() if servers is None else servers

        try:
            server = servers[index]
        except IndexError:
            raise ValueError(
                "Invalid index {} when selecting the host settings. " "Must be less than {}".format(index, len(servers))
            )

        url = server["url"]

        # go through variables and replace placeholders
        for variable_name, variable in server.get("variables", {}).items():
            used_value = variables.get(variable_name, variable["default_value"])

            if "enum_values" in variable and used_value not in variable["enum_values"]:
                raise ValueError(
                    "The variable `{}` in the host URL has invalid value " "{}. Must be {}.".format(
                        variable_name, variables[variable_name], variable["enum_values"]
                    )
                )

            url = url.replace(f"{{{variable_name}}}", used_value)

        return url

    @property
    def host(self):
        """Return generated host."""
        return self.get_host_from_settings(self.server_index, variables=self.server_variables)

    @host.setter
    def host(self, value):
        """Fix base path."""
        self._base_path = value
        self.server_index = None

    def auth_settings(self):
        """Gets Auth Settings dict for api client.

        :return: The Auth Settings information dict.
        """
        auth = {}
        if self.access_token is not None:
            auth["AuthZ"] = {
                "type": "oauth2",
                "in": "header",
                "key": "Authorization",
                "value": "Bearer " + self.access_token,
            }
        if "apiKeyAuth" in self.api_key:
            auth["apiKeyAuth"] = {
                "type": "api_key",
                "in": "header",
                "key": "DD-API-KEY",
                "value": self.get_api_key_with_prefix(
                    "apiKeyAuth",
                ),
            }
        if "appKeyAuth" in self.api_key:
            auth["appKeyAuth"] = {
                "type": "api_key",
                "in": "header",
                "key": "DD-APPLICATION-KEY",
                "value": self.get_api_key_with_prefix(
                    "appKeyAuth",
                ),
            }
        return auth
