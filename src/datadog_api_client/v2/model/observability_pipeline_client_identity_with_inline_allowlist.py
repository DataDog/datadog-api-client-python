# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.observability_pipeline_client_identity_allowlist import (
        ObservabilityPipelineClientIdentityAllowlist,
    )
    from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
        ObservabilityPipelineClientIdentityMode,
    )


class ObservabilityPipelineClientIdentityWithInlineAllowlist(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_client_identity_allowlist import (
            ObservabilityPipelineClientIdentityAllowlist,
        )
        from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
            ObservabilityPipelineClientIdentityMode,
        )

        return {
            "allowlist": (ObservabilityPipelineClientIdentityAllowlist,),
            "mode": (ObservabilityPipelineClientIdentityMode,),
        }

    attribute_map = {
        "allowlist": "allowlist",
        "mode": "mode",
    }

    def __init__(
        self_,
        allowlist: ObservabilityPipelineClientIdentityAllowlist,
        mode: Union[ObservabilityPipelineClientIdentityMode, UnsetType] = unset,
        **kwargs,
    ):
        """
        Client identity checks against an allowlist defined in the pipeline.

        :param allowlist: An allowlist of client identities. A client is allowed when any rule matches.
        :type allowlist: ObservabilityPipelineClientIdentityAllowlist

        :param mode: What happens to a client that no rule allows. ``enforce`` rejects the TLS handshake. ``audit`` accepts the client and reports that it would have been rejected.
        :type mode: ObservabilityPipelineClientIdentityMode, optional
        """
        if mode is not unset:
            kwargs["mode"] = mode
        super().__init__(kwargs)

        self_.allowlist = allowlist
