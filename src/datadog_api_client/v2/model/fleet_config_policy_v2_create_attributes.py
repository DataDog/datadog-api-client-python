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
    from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status
    from datadog_api_client.v2.model.fleet_config_policy_v2_target_package import FleetConfigPolicyV2TargetPackage


class FleetConfigPolicyV2CreateAttributes(ModelNormal):
    validations = {
        "config_operations": {
            "min_length": 1,
        },
        "name": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_config_policy_v2_status import FleetConfigPolicyV2Status
        from datadog_api_client.v2.model.fleet_config_policy_v2_target_package import FleetConfigPolicyV2TargetPackage

        return {
            "config_operations": (str,),
            "description": (str,),
            "name": (str,),
            "query": (str,),
            "status": (FleetConfigPolicyV2Status,),
            "tags": ([str], none_type),
            "target_packages": ([FleetConfigPolicyV2TargetPackage], none_type),
        }

    attribute_map = {
        "config_operations": "config_operations",
        "description": "description",
        "name": "name",
        "query": "query",
        "status": "status",
        "tags": "tags",
        "target_packages": "target_packages",
    }

    def __init__(
        self_,
        config_operations: str,
        name: str,
        description: Union[str, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        status: Union[FleetConfigPolicyV2Status, UnsetType] = unset,
        tags: Union[List[str], none_type, UnsetType] = unset,
        target_packages: Union[List[FleetConfigPolicyV2TargetPackage], none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a configuration policy.

        :param config_operations: JSON string encoding a non-empty array of installer file operations ( ``delete`` ,
            ``merge-patch`` with an object ``patch`` , or ``jq`` with an object ``arguments`` and a
            canonical add-tag, delete-tag, or replace-tag ``transform`` ). Plain text secrets marked by
            the configuration schema are extracted into ``SEC[uuid]`` references; external ``ENC[...]``
            handles are preserved. Customer-supplied ``SEC[...]`` references and ``RES[...]`` restore
            placeholders are rejected with ``400``.
        :type config_operations: str

        :param description: Optional policy description. Defaults to an empty string when omitted.
        :type description: str, optional

        :param name: Non-empty, non-whitespace human-readable name for the configuration policy.
        :type name: str

        :param query: Fleet host filter query. An omitted or empty query matches all hosts.
        :type query: str, optional

        :param status: Lifecycle status of a configuration policy.
        :type status: FleetConfigPolicyV2Status, optional

        :param tags: Policy metadata tags, separate from agent configuration tags. Omitted or ``null`` values
            become an empty array.
        :type tags: [str], none_type, optional

        :param target_packages: APM packages with names starting with the case-sensitive prefix ``datadog-apm``. Omitted
            or ``null`` values become an empty array. Non-injector packages require a version
            available in the organization's catalog; library major/minor aliases are preserved.
            Explicit ``datadog-apm-inject`` entries are stripped, and the latest available injector is
            selected automatically when an APM library is present.
        :type target_packages: [FleetConfigPolicyV2TargetPackage], none_type, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if query is not unset:
            kwargs["query"] = query
        if status is not unset:
            kwargs["status"] = status
        if tags is not unset:
            kwargs["tags"] = tags
        if target_packages is not unset:
            kwargs["target_packages"] = target_packages
        super().__init__(kwargs)

        self_.config_operations = config_operations
        self_.name = name
