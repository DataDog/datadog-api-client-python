# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_config_policy_v2_host_status_counts import (
        FleetConfigPolicyV2HostStatusCounts,
    )


class FleetConfigPolicyV2ReconciliationSummary(ModelNormal):
    _nullable = True

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_host_status_counts import (
            FleetConfigPolicyV2HostStatusCounts,
        )

        return {
            "counts_per_status": (FleetConfigPolicyV2HostStatusCounts,),
            "end_time_unix": (int, none_type),
            "high_level_status": (str,),
            "job_id": (str,),
            "start_time_unix": (int,),
        }

    attribute_map = {
        "counts_per_status": "counts_per_status",
        "end_time_unix": "end_time_unix",
        "high_level_status": "high_level_status",
        "job_id": "job_id",
        "start_time_unix": "start_time_unix",
    }

    def __init__(
        self_,
        counts_per_status: FleetConfigPolicyV2HostStatusCounts,
        end_time_unix: Union[int, none_type],
        high_level_status: str,
        job_id: str,
        start_time_unix: int,
        **kwargs,
    ):
        """
        Summary of the latest reconciliation job for the configuration policy, or ``null`` if none
        has run.

        :param counts_per_status: Number of hosts in each reconciliation status.
        :type counts_per_status: FleetConfigPolicyV2HostStatusCounts

        :param end_time_unix: Unix timestamp in seconds when the reconciliation job finished, or ``null`` if still
            running.
        :type end_time_unix: int, none_type

        :param high_level_status: High-level execution status of the reconciliation job.
        :type high_level_status: str

        :param job_id: Unique identifier of the latest reconciliation job.
        :type job_id: str

        :param start_time_unix: Unix timestamp in seconds when the reconciliation job started.
        :type start_time_unix: int
        """
        super().__init__(kwargs)

        self_.counts_per_status = counts_per_status
        self_.end_time_unix = end_time_unix
        self_.high_level_status = high_level_status
        self_.job_id = job_id
        self_.start_time_unix = start_time_unix
