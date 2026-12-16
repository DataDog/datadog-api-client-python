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
    from datadog_api_client.v2.model.telemetry_quota_notification_threshold import TelemetryQuotaNotificationThreshold


class TelemetryQuotaUpdateAttributes(ModelNormal):
    validations = {
        "dropping_threshold": {
            "inclusive_maximum": 150,
            "inclusive_minimum": 0,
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
            "inclusive_minimum": 0,
        },
        "sampling_threshold": {
            "inclusive_maximum": 149,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.telemetry_quota_notification_threshold import (
            TelemetryQuotaNotificationThreshold,
        )

        return {
            "dropping_threshold": (int,),
            "enabled": (bool,),
            "limit": (int,),
            "name": (str,),
            "notification_thresholds": ([TelemetryQuotaNotificationThreshold],),
            "sampling_rate": (int,),
            "sampling_threshold": (int,),
        }

    attribute_map = {
        "dropping_threshold": "dropping_threshold",
        "enabled": "enabled",
        "limit": "limit",
        "name": "name",
        "notification_thresholds": "notification_thresholds",
        "sampling_rate": "sampling_rate",
        "sampling_threshold": "sampling_threshold",
    }

    def __init__(
        self_,
        dropping_threshold: Union[int, UnsetType] = unset,
        enabled: Union[bool, UnsetType] = unset,
        limit: Union[int, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        notification_thresholds: Union[List[TelemetryQuotaNotificationThreshold], UnsetType] = unset,
        sampling_rate: Union[int, UnsetType] = unset,
        sampling_threshold: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a telemetry quota to update. Omitted attributes keep their current values.
        ``origin`` and ``granularity`` can't be changed.

        :param dropping_threshold: The percentage of the limit above which all events are dropped, from 1 to 150. Must be
            greater than ``sampling_threshold`` when both are set. Send ``0`` to turn off dropping.
        :type dropping_threshold: int, optional

        :param enabled: Whether the quota is enforced.
        :type enabled: bool, optional

        :param limit: The maximum number of events allowed in each quota window, from 1 to 1,000,000,000,000.
        :type limit: int, optional

        :param name: The name of the quota. At most 200 characters.
        :type name: str, optional

        :param notification_thresholds: The notification thresholds of the quota. At most 10.
        :type notification_thresholds: [TelemetryQuotaNotificationThreshold], optional

        :param sampling_rate: The percentage of events to keep while the quota is sampling, from 1 to 99. Send ``0``
            with ``sampling_threshold`` set to ``0`` to turn off sampling. Not supported for ``metrics``
            quotas.
        :type sampling_rate: int, optional

        :param sampling_threshold: The percentage of the limit above which events are sampled, from 1 to 149. Send ``0`` with
            ``sampling_rate`` set to ``0`` to turn off sampling. Not supported for ``metrics`` quotas.
        :type sampling_threshold: int, optional
        """
        if dropping_threshold is not unset:
            kwargs["dropping_threshold"] = dropping_threshold
        if enabled is not unset:
            kwargs["enabled"] = enabled
        if limit is not unset:
            kwargs["limit"] = limit
        if name is not unset:
            kwargs["name"] = name
        if notification_thresholds is not unset:
            kwargs["notification_thresholds"] = notification_thresholds
        if sampling_rate is not unset:
            kwargs["sampling_rate"] = sampling_rate
        if sampling_threshold is not unset:
            kwargs["sampling_threshold"] = sampling_threshold
        super().__init__(kwargs)
