# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_config_policy_v2_reconciliation_summary import (
        FleetConfigPolicyV2ReconciliationSummary,
    )
    from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status
    from datadog_api_client.v2.model.fleet_config_policy_v2_target_package import FleetConfigPolicyV2TargetPackage


class FleetConfigPolicyV2Attributes(ModelNormal):
    validations = {
        "version": {
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_reconciliation_summary import (
            FleetConfigPolicyV2ReconciliationSummary,
        )
        from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status
        from datadog_api_client.v2.model.fleet_config_policy_v2_target_package import FleetConfigPolicyV2TargetPackage

        return {
            "config_operations": (str,),
            "created_at_unix": (int,),
            "created_by": (str,),
            "description": (str,),
            "latest_reconciliation": (FleetConfigPolicyV2ReconciliationSummary,),
            "name": (str,),
            "query": (str,),
            "status": (FleetConfigPolicyV2Status,),
            "tags": ([str],),
            "target_packages": ([FleetConfigPolicyV2TargetPackage],),
            "updated_at_unix": (int,),
            "updated_by": (str,),
            "version": (int,),
        }

    attribute_map = {
        "config_operations": "config_operations",
        "created_at_unix": "created_at_unix",
        "created_by": "created_by",
        "description": "description",
        "latest_reconciliation": "latest_reconciliation",
        "name": "name",
        "query": "query",
        "status": "status",
        "tags": "tags",
        "target_packages": "target_packages",
        "updated_at_unix": "updated_at_unix",
        "updated_by": "updated_by",
        "version": "version",
    }

    def __init__(
        self_,
        config_operations: str,
        description: str,
        latest_reconciliation: Union[FleetConfigPolicyV2ReconciliationSummary, none_type],
        name: str,
        query: str,
        status: FleetConfigPolicyV2Status,
        tags: List[str],
        target_packages: List[FleetConfigPolicyV2TargetPackage],
        version: int,
        created_at_unix: Union[int, UnsetType] = unset,
        created_by: Union[str, UnsetType] = unset,
        updated_at_unix: Union[int, UnsetType] = unset,
        updated_by: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of a Fleet Automation configuration policy returned on read.

        :param config_operations: JSON-encoded array of installer file operations. Extracted secrets are represented as
            ``SEC[uuid]`` references, never plain text.
        :type config_operations: str

        :param created_at_unix: Unix timestamp in seconds when the configuration policy was created.
        :type created_at_unix: int, optional

        :param created_by: Handle of the authenticated user or service account that created the configuration policy.
        :type created_by: str, optional

        :param description: Description of the configuration policy.
        :type description: str

        :param latest_reconciliation: Summary of the latest reconciliation job for the configuration policy, or ``null`` if none
            has run.
        :type latest_reconciliation: FleetConfigPolicyV2ReconciliationSummary, none_type

        :param name: Human-readable name of the configuration policy.
        :type name: str

        :param query: Fleet host filter query. An empty string matches all hosts.
        :type query: str

        :param status: Lifecycle status of a configuration policy.
        :type status: FleetConfigPolicyV2Status

        :param tags: Policy metadata tags, separate from agent configuration tags.
        :type tags: [str]

        :param target_packages: Prepared APM packages managed by the configuration policy.
        :type target_packages: [FleetConfigPolicyV2TargetPackage]

        :param updated_at_unix: Unix timestamp in seconds when the configuration policy was last updated.
        :type updated_at_unix: int, optional

        :param updated_by: Handle of the authenticated user or service account that last updated the configuration policy.
        :type updated_by: str, optional

        :param version: Server-owned version, starting at 1 and incremented on each replacement.
        :type version: int
        """
        if created_at_unix is not unset:
            kwargs["created_at_unix"] = created_at_unix
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if updated_at_unix is not unset:
            kwargs["updated_at_unix"] = updated_at_unix
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        super().__init__(kwargs)

        self_.config_operations = config_operations
        self_.description = description
        self_.latest_reconciliation = latest_reconciliation
        self_.name = name
        self_.query = query
        self_.status = status
        self_.tags = tags
        self_.target_packages = target_packages
        self_.version = version
