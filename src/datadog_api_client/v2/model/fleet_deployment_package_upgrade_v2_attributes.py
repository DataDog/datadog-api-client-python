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
    from datadog_api_client.v2.model.fleet_deployment_package import FleetDeploymentPackage


class FleetDeploymentPackageUpgradeV2Attributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_deployment_package import FleetDeploymentPackage

        return {
            "dry_run": (bool,),
            "filter_query": (str,),
            "target_packages": ([FleetDeploymentPackage],),
        }

    attribute_map = {
        "dry_run": "dry_run",
        "filter_query": "filter_query",
        "target_packages": "target_packages",
    }

    def __init__(
        self_,
        filter_query: str,
        target_packages: List[FleetDeploymentPackage],
        dry_run: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a new v2 package upgrade deployment.

        :param dry_run: Set to ``true`` to validate the target packages and versions against the catalog
            and resolve target hosts without creating or starting a deployment. At runtime,
            dry-run requests return HTTP 200 with ``data.id`` set to ``"dry-run"`` and the
            validation result in ``data.attributes.dry_run``.
        :type dry_run: bool, optional

        :param filter_query: Query used to filter and select target hosts for the deployment. Uses the Datadog query syntax.
        :type filter_query: str

        :param target_packages: List of packages and their target versions to deploy to the selected hosts.
        :type target_packages: [FleetDeploymentPackage]
        """
        if dry_run is not unset:
            kwargs["dry_run"] = dry_run
        super().__init__(kwargs)

        self_.filter_query = filter_query
        self_.target_packages = target_packages
