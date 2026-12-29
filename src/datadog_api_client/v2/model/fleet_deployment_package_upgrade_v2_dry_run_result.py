# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Dict, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class FleetDeploymentPackageUpgradeV2DryRunResult(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "non_upgradable_by_reason": ({str: (int,)},),
            "non_upgradable_hosts": (int,),
            "packages_validated": (bool,),
        }

    attribute_map = {
        "non_upgradable_by_reason": "non_upgradable_by_reason",
        "non_upgradable_hosts": "non_upgradable_hosts",
        "packages_validated": "packages_validated",
    }

    def __init__(
        self_,
        non_upgradable_by_reason: Union[Dict[str, int], UnsetType] = unset,
        non_upgradable_hosts: Union[int, UnsetType] = unset,
        packages_validated: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Validation result of a package upgrade deployment dry run. Populated only when
        ``dry_run`` is ``true`` on ``POST /api/v2/fleet/deployments/upgrade`` ; absent on real
        deployments and list responses.

        :param non_upgradable_by_reason: Breakdown of ineligible host counts by reason. Only includes reasons with a
            non-zero count. Absent from the response when no targeted host is ineligible.
        :type non_upgradable_by_reason: {str: (int,)}, optional

        :param non_upgradable_hosts: Number of targeted hosts that are not eligible for this package upgrade.
        :type non_upgradable_hosts: int, optional

        :param packages_validated: Whether the target packages and versions passed catalog validation.
        :type packages_validated: bool, optional
        """
        if non_upgradable_by_reason is not unset:
            kwargs["non_upgradable_by_reason"] = non_upgradable_by_reason
        if non_upgradable_hosts is not unset:
            kwargs["non_upgradable_hosts"] = non_upgradable_hosts
        if packages_validated is not unset:
            kwargs["packages_validated"] = packages_validated
        super().__init__(kwargs)
