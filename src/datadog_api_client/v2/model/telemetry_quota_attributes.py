# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.telemetry_quota_granularity import TelemetryQuotaGranularity
    from datadog_api_client.v2.model.telemetry_quota_notification_threshold import TelemetryQuotaNotificationThreshold
    from datadog_api_client.v2.model.telemetry_quota_origin import TelemetryQuotaOrigin
    from datadog_api_client.v2.model.telemetry_quota_status import TelemetryQuotaStatus


class TelemetryQuotaAttributes(ModelNormal):
    validations = {
        "dropping_threshold": {
            "inclusive_maximum": 150,
            "inclusive_minimum": 1,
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
        from datadog_api_client.v2.model.telemetry_quota_status import TelemetryQuotaStatus

        return {
            "created_at": (datetime,),
            "created_by": (UUID,),
            "dropping_threshold": (int,),
            "enabled": (bool,),
            "granularity": (TelemetryQuotaGranularity,),
            "limit": (int,),
            "name": (str,),
            "notification_thresholds": ([TelemetryQuotaNotificationThreshold],),
            "origin": (TelemetryQuotaOrigin,),
            "sampling_rate": (int,),
            "sampling_threshold": (int,),
            "status": (TelemetryQuotaStatus,),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "created_at": "created_at",
        "created_by": "created_by",
        "dropping_threshold": "dropping_threshold",
        "enabled": "enabled",
        "granularity": "granularity",
        "limit": "limit",
        "name": "name",
        "notification_thresholds": "notification_thresholds",
        "origin": "origin",
        "sampling_rate": "sampling_rate",
        "sampling_threshold": "sampling_threshold",
        "status": "status",
        "updated_at": "updated_at",
    }

    def __init__(
        self_,
        created_at: datetime,
        enabled: bool,
        granularity: TelemetryQuotaGranularity,
        limit: int,
        name: str,
        notification_thresholds: List[TelemetryQuotaNotificationThreshold],
        origin: TelemetryQuotaOrigin,
        updated_at: datetime,
        created_by: Union[UUID, UnsetType] = unset,
        dropping_threshold: Union[int, UnsetType] = unset,
        sampling_rate: Union[int, UnsetType] = unset,
        sampling_threshold: Union[int, UnsetType] = unset,
        status: Union[TelemetryQuotaStatus, UnsetType] = unset,
        **kwargs,
    ):
        """
        The attributes of a telemetry quota.

        :param created_at: The time the quota was created.
        :type created_at: datetime

        :param created_by: The UUID of the user who created the quota.
        :type created_by: UUID, optional

        :param dropping_threshold: The percentage of the limit above which all events are dropped. Omitted when dropping is
            turned off.
        :type dropping_threshold: int, optional

        :param enabled: Whether the quota is enforced.
        :type enabled: bool

        :param granularity: The length of the quota window: ``daily`` or ``monthly``. Set when the quota is created; it
            can't be changed.
        :type granularity: TelemetryQuotaGranularity

        :param limit: The maximum number of events allowed in each quota window.
        :type limit: int

        :param name: The name of the quota.
        :type name: str

        :param notification_thresholds: The notification thresholds of the quota. At most 10.
        :type notification_thresholds: [TelemetryQuotaNotificationThreshold]

        :param origin: The telemetry source the quota applies to. Set when the quota is created; it can't be changed.
        :type origin: TelemetryQuotaOrigin

        :param sampling_rate: The percentage of events kept while the quota is sampling. Omitted when sampling is
            turned off.
        :type sampling_rate: int, optional

        :param sampling_threshold: The percentage of the limit above which events are sampled. Omitted when sampling is
            turned off.
        :type sampling_threshold: int, optional

        :param status: The current enforcement status of the quota.

            * ``ok`` : no notification threshold has been crossed.
            * ``notified`` : a notification threshold has been crossed, but events aren't being limited.
            * ``quota_met`` : usage has reached the limit, but no sampling or dropping applies yet.
            * ``sampling`` : the quota is sampling events.
            * ``dropping`` : the quota is dropping events.
            * ``disabled`` : the quota isn't enabled.
        :type status: TelemetryQuotaStatus, optional

        :param updated_at: The time the quota was last updated.
        :type updated_at: datetime
        """
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if dropping_threshold is not unset:
            kwargs["dropping_threshold"] = dropping_threshold
        if sampling_rate is not unset:
            kwargs["sampling_rate"] = sampling_rate
        if sampling_threshold is not unset:
            kwargs["sampling_threshold"] = sampling_threshold
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.enabled = enabled
        self_.granularity = granularity
        self_.limit = limit
        self_.name = name
        self_.notification_thresholds = notification_thresholds
        self_.origin = origin
        self_.updated_at = updated_at
