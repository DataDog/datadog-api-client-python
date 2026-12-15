# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_account_management.v2.model.oidc_cloud_auth_claim_matcher import OIDCCloudAuthClaimMatcher


class OIDCCloudAuthIntakeMappingAttributesResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_account_management.v2.model.oidc_cloud_auth_claim_matcher import (
            OIDCCloudAuthClaimMatcher,
        )

        return {
            "capabilities": ([str],),
            "claim_matchers": ([OIDCCloudAuthClaimMatcher],),
            "created_at": (datetime,),
            "created_by": (UUID,),
            "identity_pattern": (str,),
            "provider_id": (UUID,),
            "updated_at": (datetime,),
            "updated_by": (UUID,),
        }

    attribute_map = {
        "capabilities": "capabilities",
        "claim_matchers": "claim_matchers",
        "created_at": "created_at",
        "created_by": "created_by",
        "identity_pattern": "identity_pattern",
        "provider_id": "provider_id",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
    }
    read_only_vars = {
        "created_at",
        "created_by",
        "updated_at",
        "updated_by",
    }

    def __init__(
        self_,
        capabilities: Union[List[str], UnsetType] = unset,
        claim_matchers: Union[List[OIDCCloudAuthClaimMatcher], UnsetType] = unset,
        created_at: Union[datetime, UnsetType] = unset,
        created_by: Union[UUID, UnsetType] = unset,
        identity_pattern: Union[str, UnsetType] = unset,
        provider_id: Union[UUID, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        updated_by: Union[UUID, UnsetType] = unset,
        **kwargs,
    ):
        """
        Stored Custom OIDC intake mapping attributes.

        :param capabilities: Workload capabilities enabled on the intake mapping. Supported values are ``par_enrollment`` (Private Action Runner enrollment; adding or removing it requires the ``on_prem_runner_write`` permission in addition to the permission to edit the mapping) and ``remote_config`` (ordinary Agent Remote Configuration, distinct from Remote Configuration Secrets; adding or removing it requires the permission to edit the mapping only). Private Action Runner requires Remote Configuration, so include ``remote_config`` when enabling ``par_enrollment``. Removing a capability stops new workload token issuance for that capability once observed, while already-issued workload tokens for that capability remain valid until expiry (up to 5 minutes). If you omit this field when you create a mapping, no capabilities are enabled. The API rejects unknown and duplicate values.
        :type capabilities: [str], optional

        :param claim_matchers: Claim conditions that a token must match. A mapping uses either ``claim_matchers`` or ``identity_pattern``.
        :type claim_matchers: [OIDCCloudAuthClaimMatcher], optional

        :param created_at: Time the configuration was created.
        :type created_at: datetime, optional

        :param created_by: UUID of the user who created the configuration.
        :type created_by: UUID, optional

        :param identity_pattern: Legacy glob pattern matched against the provider identity claim. A mapping uses either
            ``identity_pattern`` or ``claim_matchers``.
        :type identity_pattern: str, optional

        :param provider_id: UUID of the registered Custom OIDC provider.
        :type provider_id: UUID, optional

        :param updated_at: Time the configuration was last updated.
        :type updated_at: datetime, optional

        :param updated_by: UUID of the user who last updated the configuration.
        :type updated_by: UUID, optional
        """
        if capabilities is not unset:
            kwargs["capabilities"] = capabilities
        if claim_matchers is not unset:
            kwargs["claim_matchers"] = claim_matchers
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if identity_pattern is not unset:
            kwargs["identity_pattern"] = identity_pattern
        if provider_id is not unset:
            kwargs["provider_id"] = provider_id
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        super().__init__(kwargs)
