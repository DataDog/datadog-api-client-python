# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_claim_matcher_create import (
        OIDCCloudAuthClaimMatcherCreate,
    )


class OIDCCloudAuthIntakeMappingCreateAttributes(ModelNormal):
    validations = {
        "identity_pattern": {
            "max_length": 500,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_claim_matcher_create import (
            OIDCCloudAuthClaimMatcherCreate,
        )

        return {
            "capabilities": ([str],),
            "claim_matchers": ([OIDCCloudAuthClaimMatcherCreate],),
            "identity_pattern": (str,),
            "provider_id": (UUID,),
        }

    attribute_map = {
        "capabilities": "capabilities",
        "claim_matchers": "claim_matchers",
        "identity_pattern": "identity_pattern",
        "provider_id": "provider_id",
    }

    def __init__(
        self_,
        provider_id: UUID,
        capabilities: Union[List[str], UnsetType] = unset,
        claim_matchers: Union[List[OIDCCloudAuthClaimMatcherCreate], UnsetType] = unset,
        identity_pattern: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating a Custom OIDC intake mapping.

        :param capabilities: Workload capabilities enabled on the intake mapping. Supported values are ``par_enrollment`` (Private Action Runner enrollment; adding or removing it requires the ``on_prem_runner_write`` permission in addition to the permission to edit the mapping) and ``remote_config`` (ordinary Agent Remote Configuration, distinct from Remote Configuration Secrets; adding or removing it requires the permission to edit the mapping only). Private Action Runner requires Remote Configuration, so include ``remote_config`` when enabling ``par_enrollment``. Removing a capability stops new workload token issuance for that capability once observed, while already-issued workload tokens for that capability remain valid until expiry (up to 5 minutes). If you omit this field when you create a mapping, no capabilities are enabled. The API rejects unknown and duplicate values.
        :type capabilities: [str], optional

        :param claim_matchers: Claim conditions that a token must match. Every condition must match. Provide ``claim_matchers``
            or ``identity_pattern`` , but not both. You can omit this field when the provider's issuer or
            ``required_claims`` already restrict tokens to your organization.
        :type claim_matchers: [OIDCCloudAuthClaimMatcherCreate], optional

        :param identity_pattern: Legacy glob pattern matched against the provider identity claim, up to 500 UTF-8 bytes. Provide
            ``identity_pattern`` or ``claim_matchers`` , but not both. Datadog recommends ``claim_matchers``.
        :type identity_pattern: str, optional

        :param provider_id: UUID of the registered Custom OIDC provider.
        :type provider_id: UUID
        """
        if capabilities is not unset:
            kwargs["capabilities"] = capabilities
        if claim_matchers is not unset:
            kwargs["claim_matchers"] = claim_matchers
        if identity_pattern is not unset:
            kwargs["identity_pattern"] = identity_pattern
        super().__init__(kwargs)

        self_.provider_id = provider_id
