# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class AWSCloudAuthIntakeMappingAttributesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "arn_pattern": (str,),
            "capabilities": ([str],),
            "par_enrollment_enabled": (bool,),
        }

    attribute_map = {
        "arn_pattern": "arn_pattern",
        "capabilities": "capabilities",
        "par_enrollment_enabled": "par_enrollment_enabled",
    }
    read_only_vars = {
        "par_enrollment_enabled",
    }

    def __init__(
        self_,
        arn_pattern: str,
        capabilities: Union[List[str], UnsetType] = unset,
        par_enrollment_enabled: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for AWS cloud authentication intake mapping response.

        :param arn_pattern: AWS caller ARN pattern allowed to authenticate for telemetry submission. ARN syntax and AWS integration membership are validated by the server. For an assumed role, use the STS assumed-role ARN with a trailing /* wildcard to match its sessions.
        :type arn_pattern: str

        :param capabilities: Workload capabilities enabled on the intake mapping. Supported values are ``par_enrollment`` (Private Action Runner enrollment; adding or removing it requires the ``on_prem_runner_write`` permission in addition to the permission to edit the mapping) and ``remote_config`` (ordinary Agent Remote Configuration, distinct from Remote Configuration Secrets; adding or removing it requires the permission to edit the mapping only). Private Action Runner requires Remote Configuration, so include ``remote_config`` when enabling ``par_enrollment``. Removing a capability stops new workload token issuance for that capability once observed, while already-issued workload tokens for that capability remain valid until expiry (up to 5 minutes). If you omit this field when you create a mapping, no capabilities are enabled. The API rejects unknown and duplicate values.
        :type capabilities: [str], optional

        :param par_enrollment_enabled: Deprecated. Use ``capabilities`` instead. Whether Private Action Runner enrollment is enabled for this mapping. **Deprecated**.
        :type par_enrollment_enabled: bool, optional
        """
        if capabilities is not unset:
            kwargs["capabilities"] = capabilities
        if par_enrollment_enabled is not unset:
            kwargs["par_enrollment_enabled"] = par_enrollment_enabled
        super().__init__(kwargs)

        self_.arn_pattern = arn_pattern
