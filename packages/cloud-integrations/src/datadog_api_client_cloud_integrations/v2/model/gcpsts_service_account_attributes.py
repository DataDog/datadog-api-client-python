# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_integrations.v2.model.gcp_metric_namespace_config import GCPMetricNamespaceConfig
    from datadog_api_client_cloud_integrations.v2.model.gcp_monitored_resource_config import GCPMonitoredResourceConfig
    from datadog_api_client_cloud_integrations.v2.model.gcp_project_filter_config import GCPProjectFilterConfig


class GCPSTSServiceAccountAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_integrations.v2.model.gcp_metric_namespace_config import GCPMetricNamespaceConfig
        from datadog_api_client_cloud_integrations.v2.model.gcp_monitored_resource_config import (
            GCPMonitoredResourceConfig,
        )
        from datadog_api_client_cloud_integrations.v2.model.gcp_project_filter_config import GCPProjectFilterConfig

        return {
            "account_tags": ([str],),
            "automute": (bool,),
            "client_email": (str,),
            "cloud_run_revision_filters": ([str],),
            "host_filters": ([str],),
            "is_cspm_enabled": (bool,),
            "is_global_location_enabled": (bool,),
            "is_org_folder_resource_collection_enabled": (bool,),
            "is_per_project_quota_enabled": (bool,),
            "is_resource_change_collection_enabled": (bool,),
            "is_security_command_center_enabled": (bool,),
            "metric_namespace_configs": ([GCPMetricNamespaceConfig],),
            "monitored_resource_configs": ([GCPMonitoredResourceConfig],),
            "project_filter_configs": ([GCPProjectFilterConfig],),
            "region_filter_configs": ([str],),
            "resource_collection_enabled": (bool,),
        }

    attribute_map = {
        "account_tags": "account_tags",
        "automute": "automute",
        "client_email": "client_email",
        "cloud_run_revision_filters": "cloud_run_revision_filters",
        "host_filters": "host_filters",
        "is_cspm_enabled": "is_cspm_enabled",
        "is_global_location_enabled": "is_global_location_enabled",
        "is_org_folder_resource_collection_enabled": "is_org_folder_resource_collection_enabled",
        "is_per_project_quota_enabled": "is_per_project_quota_enabled",
        "is_resource_change_collection_enabled": "is_resource_change_collection_enabled",
        "is_security_command_center_enabled": "is_security_command_center_enabled",
        "metric_namespace_configs": "metric_namespace_configs",
        "monitored_resource_configs": "monitored_resource_configs",
        "project_filter_configs": "project_filter_configs",
        "region_filter_configs": "region_filter_configs",
        "resource_collection_enabled": "resource_collection_enabled",
    }

    def __init__(
        self_,
        account_tags: Union[List[str], UnsetType] = unset,
        automute: Union[bool, UnsetType] = unset,
        client_email: Union[str, UnsetType] = unset,
        cloud_run_revision_filters: Union[List[str], UnsetType] = unset,
        host_filters: Union[List[str], UnsetType] = unset,
        is_cspm_enabled: Union[bool, UnsetType] = unset,
        is_global_location_enabled: Union[bool, UnsetType] = unset,
        is_org_folder_resource_collection_enabled: Union[bool, UnsetType] = unset,
        is_per_project_quota_enabled: Union[bool, UnsetType] = unset,
        is_resource_change_collection_enabled: Union[bool, UnsetType] = unset,
        is_security_command_center_enabled: Union[bool, UnsetType] = unset,
        metric_namespace_configs: Union[List[GCPMetricNamespaceConfig], UnsetType] = unset,
        monitored_resource_configs: Union[List[GCPMonitoredResourceConfig], UnsetType] = unset,
        project_filter_configs: Union[List[GCPProjectFilterConfig], UnsetType] = unset,
        region_filter_configs: Union[List[str], UnsetType] = unset,
        resource_collection_enabled: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes associated with your service account.

        :param account_tags: Tags to be associated with GCP metrics and service checks from your account.
        :type account_tags: [str], optional

        :param automute: Silence monitors for expected GCE instance shutdowns.
        :type automute: bool, optional

        :param client_email: Your service account email address.
        :type client_email: str, optional

        :param cloud_run_revision_filters: List of filters to limit the Cloud Run revisions that are pulled into Datadog by using tags.
            Only Cloud Run revision resources that apply to specified filters are imported into Datadog.
            **Note:** This field is deprecated. Instead, use ``monitored_resource_configs`` with ``type=cloud_run_revision`` **Deprecated**.
        :type cloud_run_revision_filters: [str], optional

        :param host_filters: List of filters to limit the VM instances that are pulled into Datadog by using tags.
            Only VM instance resources that apply to specified filters are imported into Datadog.
            **Note:** This field is deprecated. Instead, use ``monitored_resource_configs`` with ``type=gce_instance`` **Deprecated**.
        :type host_filters: [str], optional

        :param is_cspm_enabled: When enabled, Datadog will activate the Cloud Security Monitoring product for this service account. Note: This requires resource_collection_enabled or is_org_folder_resource_collection_enabled to be set to true.
        :type is_cspm_enabled: bool, optional

        :param is_global_location_enabled: When enabled, Datadog collects metrics where location is explicitly stated as "global" or where location information cannot be deduced from GCP labels.
        :type is_global_location_enabled: bool, optional

        :param is_org_folder_resource_collection_enabled: When enabled, Datadog scans for organization and folder-level resources
            under the organization the service account belongs to.
        :type is_org_folder_resource_collection_enabled: bool, optional

        :param is_per_project_quota_enabled: When enabled, Datadog applies the ``X-Goog-User-Project`` header, attributing Google Cloud billing and quota usage to the project being monitored rather than the default service account project.
        :type is_per_project_quota_enabled: bool, optional

        :param is_resource_change_collection_enabled: When enabled, Datadog scans for all resource change data in your Google Cloud environment.
        :type is_resource_change_collection_enabled: bool, optional

        :param is_security_command_center_enabled: When enabled, Datadog will attempt to collect Security Command Center Findings. Note: This requires additional permissions on the service account.
        :type is_security_command_center_enabled: bool, optional

        :param metric_namespace_configs: Configurations for GCP metric namespaces.
        :type metric_namespace_configs: [GCPMetricNamespaceConfig], optional

        :param monitored_resource_configs: Configurations for GCP monitored resources.
        :type monitored_resource_configs: [GCPMonitoredResourceConfig], optional

        :param project_filter_configs: Configurations that limit which GCP projects Datadog monitors, out of the projects this service
            account can access. Each type can have at most one configuration. A project is monitored only if
            it passes the filters of every configured type. By default, Datadog monitors every project the
            service account can access. When updating a service account, omit this field to keep the current
            filters, or send an empty list to remove them.
        :type project_filter_configs: [GCPProjectFilterConfig], optional

        :param region_filter_configs: Configurations for GCP location filtering, such as region, multi-region, or zone. Only monitored resources that match the specified regions are imported into Datadog. By default, Datadog collects from all locations.
        :type region_filter_configs: [str], optional

        :param resource_collection_enabled: When enabled, Datadog scans for all project-level resources in your GCP environment.
        :type resource_collection_enabled: bool, optional
        """
        if account_tags is not unset:
            kwargs["account_tags"] = account_tags
        if automute is not unset:
            kwargs["automute"] = automute
        if client_email is not unset:
            kwargs["client_email"] = client_email
        if cloud_run_revision_filters is not unset:
            kwargs["cloud_run_revision_filters"] = cloud_run_revision_filters
        if host_filters is not unset:
            kwargs["host_filters"] = host_filters
        if is_cspm_enabled is not unset:
            kwargs["is_cspm_enabled"] = is_cspm_enabled
        if is_global_location_enabled is not unset:
            kwargs["is_global_location_enabled"] = is_global_location_enabled
        if is_org_folder_resource_collection_enabled is not unset:
            kwargs["is_org_folder_resource_collection_enabled"] = is_org_folder_resource_collection_enabled
        if is_per_project_quota_enabled is not unset:
            kwargs["is_per_project_quota_enabled"] = is_per_project_quota_enabled
        if is_resource_change_collection_enabled is not unset:
            kwargs["is_resource_change_collection_enabled"] = is_resource_change_collection_enabled
        if is_security_command_center_enabled is not unset:
            kwargs["is_security_command_center_enabled"] = is_security_command_center_enabled
        if metric_namespace_configs is not unset:
            kwargs["metric_namespace_configs"] = metric_namespace_configs
        if monitored_resource_configs is not unset:
            kwargs["monitored_resource_configs"] = monitored_resource_configs
        if project_filter_configs is not unset:
            kwargs["project_filter_configs"] = project_filter_configs
        if region_filter_configs is not unset:
            kwargs["region_filter_configs"] = region_filter_configs
        if resource_collection_enabled is not unset:
            kwargs["resource_collection_enabled"] = resource_collection_enabled
        super().__init__(kwargs)
