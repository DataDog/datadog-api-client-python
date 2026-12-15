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
    from datadog_api_client_integrations.v2.model.snowflake_account_usage_metrics_integration_dataflow_settings_request import (
        SnowflakeAccountUsageMetricsIntegrationDataflowSettingsRequest,
    )


class SnowflakeAccountUsageMetricsIntegrationDataflowRequest(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client_integrations.v2.model.snowflake_account_usage_metrics_integration_dataflow_settings_request import (
            SnowflakeAccountUsageMetricsIntegrationDataflowSettingsRequest,
        )

        return {
            "enabled": (bool,),
            "settings": (SnowflakeAccountUsageMetricsIntegrationDataflowSettingsRequest,),
        }

    attribute_map = {
        "enabled": "enabled",
        "settings": "settings",
    }

    def __init__(
        self_,
        enabled: Union[bool, UnsetType] = unset,
        settings: Union[SnowflakeAccountUsageMetricsIntegrationDataflowSettingsRequest, UnsetType] = unset,
        **kwargs,
    ):
        """
        Account-level usage metrics read from the Snowflake ``ACCOUNT_USAGE`` schema, covering storage usage, credit consumption, and query activity.

        :param enabled: Whether Datadog collects this data. Defaults to ``false`` ; set to ``true`` to start collection.
        :type enabled: bool, optional

        :param settings: Settings of the account usage metrics dataflow. Only the fields provided are changed.
        :type settings: SnowflakeAccountUsageMetricsIntegrationDataflowSettingsRequest, optional
        """
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if settings is not unset:
            kwargs["settings"] = settings
        super().__init__(kwargs)
