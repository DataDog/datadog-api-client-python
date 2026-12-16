# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.telemetry_quota_granularity import TelemetryQuotaGranularity
    from datadog_api_client.v2.model.telemetry_quota_notification_threshold import TelemetryQuotaNotificationThreshold
    from datadog_api_client.v2.model.telemetry_quota_origin import TelemetryQuotaOrigin


class TelemetryQuotaCreateAttributes(ModelNormal):
    validations = {
        "dropping_threshold": {
            "inclusive_maximum": 150,
            "inclusive_minimum": 1,
        },
        "limit": {
            "inclusive_maximum": 1000000000000,
            "inclusive_minimum": 1,
        },
        "name": {
            "max_length": 200,
            "min_length": 1,
        },
        "notification_thresholds": {
            "max_items": 10,
        },
        "sampling_rate": {
            "inclusive_maximum": 99,
            "inclusive_minimum": 1,
        },
        "sampling_threshold": {
            "inclusive_maximum": 149,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_granularity import TelemetryQuotaGranularity
        from datadog_api_client.v2.model.telemetry_quota_notification_threshold import (
            TelemetryQuotaNotificationThreshold,
        )
        from datadog_api_client.v2.model.telemetry_quota_origin import TelemetryQuotaOrigin

        return {
            "dropping_threshold": (int,),
            "enabled": (bool,),
            "granularity": (TelemetryQuotaGranularity,),
            "limit": (int,),
            "name": (str,),
            "notification_thresholds": ([TelemetryQuotaNotificationThreshold],),
            "origin": (TelemetryQuotaOrigin,),
            "sampling_rate": (int,),
            "sampling_threshold": (int,),
        }

    attribute_map = {
        "dropping_threshold": "dropping_threshold",
        "enabled": "enabled",
        "granularity": "granularity",
        "limit": "limit",
        "name": "name",
        "notification_thresholds": "notification_thresholds",
        "origin": "origin",
        "sampling_rate": "sampling_rate",
        "sampling_threshold": "sampling_threshold",
    }

    def __init__(
        self_,
        granularity: TelemetryQuotaGranularity,
        limit: int,
        name: str,
        origin: TelemetryQuotaOrigin,
        dropping_threshold: Union[int, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        notification_thresholds: Union[List[TelemetryQuotaNotificationThreshold], UnsetType] = unset,
        sampling_rate: Union[int, UnsetType] = unset,
        sampling_threshold: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a new telemetry quota. To sample events, set both ``sampling_rate`` and
        ``sampling_threshold`` ; sampling isn't supported for ``metrics`` quotas.

        :param dropping_threshold: The percentage of the limit above which all events are dropped, from 1 to 150. Must be
            greater than ``sampling_threshold`` when both are set.
        :type dropping_threshold: int, optional

        :param enabled: Whether the quota is enforced. Defaults to ``true``.
        :type enabled: bool, optional

        :param granularity: The length of the quota window: ``daily`` or ``monthly``. Set when the quota is created; it
            can't be changed.
        :type granularity: TelemetryQuotaGranularity

        :param limit: The maximum number of events allowed in each quota window, from 1 to 1,000,000,000,000.
        :type limit: int

        :param name: The name of the quota. At most 200 characters.
        :type name: str

        :param notification_thresholds: The notification thresholds of the quota. At most 10.
        :type notification_thresholds: [TelemetryQuotaNotificationThreshold], optional

        :param origin: The telemetry source the quota applies to. Set when the quota is created; it can't be changed.
        :type origin: TelemetryQuotaOrigin

        :param sampling_rate: The percentage of events to keep while the quota is sampling, from 1 to 99. Requires
            ``sampling_threshold``. Not supported for ``metrics`` quotas.
        :type sampling_rate: int, optional

        :param sampling_threshold: The percentage of the limit above which events are sampled, from 1 to 149. Requires
            ``sampling_rate``. Not supported for ``metrics`` quotas.
        :type sampling_threshold: int, optional
        """
        if dropping_threshold is not unset:
            kwargs["dropping_threshold"] = dropping_threshold
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if notification_thresholds is not unset:
            kwargs["notification_thresholds"] = notification_thresholds
        if sampling_rate is not unset:
            kwargs["sampling_rate"] = sampling_rate
        if sampling_threshold is not unset:
            kwargs["sampling_threshold"] = sampling_threshold
        super().__init__(kwargs)

        self_.granularity = granularity
        self_.limit = limit
        self_.name = name
        self_.origin = origin
