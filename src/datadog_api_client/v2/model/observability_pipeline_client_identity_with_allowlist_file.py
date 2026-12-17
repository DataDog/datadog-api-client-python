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
    from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
        ObservabilityPipelineClientIdentityMode,
    )


class ObservabilityPipelineClientIdentityWithAllowlistFile(ModelNormal):
    validations = {
        "allowlist_file": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_client_identity_mode import (
            ObservabilityPipelineClientIdentityMode,
        )

        return {
            "allowlist_file": (str,),
            "mode": (ObservabilityPipelineClientIdentityMode,),
        }

    attribute_map = {
        "allowlist_file": "allowlist_file",
        "mode": "mode",
    }

    def __init__(
        self_, allowlist_file: str, mode: Union[ObservabilityPipelineClientIdentityMode, UnsetType] = unset, **kwargs
    ):
        """
        Client identity checks against an allowlist file.

        :param allowlist_file: Path to an allowlist file, relative to the ``config`` subdirectory of the Worker's data directory. The Worker reloads the file when it changes. Must not contain parent directory ( ``..`` ) references.
        :type allowlist_file: str

        :param mode: What happens to a client that no rule allows. ``enforce`` rejects the TLS handshake. ``audit`` accepts the client and reports that it would have been rejected.
        :type mode: ObservabilityPipelineClientIdentityMode, optional
        """
        if mode is not unset:
            kwargs["mode"] = mode
        super().__init__(kwargs)

        self_.allowlist_file = allowlist_file
