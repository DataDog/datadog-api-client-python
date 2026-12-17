# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineClientIdentity(ModelComposed):
    def __init__(self, **kwargs):
        """
        Restricts which clients may connect, based on the identities in their TLS certificate. Checks run during the TLS handshake, after the client certificate chain is validated against ``ca_file`` , and never relax that validation.
        Requires ``verify_certificate: true`` and ``ca_file``. Set exactly one of ``allowlist_file`` or ``allowlist``.
        When ``client_identity`` is set, the Worker closes each connection after 300 seconds by default, so that clients removed from the allowlist are disconnected. On ``splunk_tcp`` sources, ``max_connection_duration_secs`` overrides this default.
        Requires Observability Pipelines Worker 2.27 or later.

        :param allowlist_file: Path to an allowlist file, relative to the `config` subdirectory of the Worker's data directory. The Worker reloads the file when it changes. Must not contain parent directory (`..`) references.
        :type allowlist_file: str

        :param mode: What happens to a client that no rule allows. `enforce` rejects the TLS handshake. `audit` accepts the client and reports that it would have been rejected.
        :type mode: ObservabilityPipelineClientIdentityMode, optional

        :param allowlist: An allowlist of client identities. A client is allowed when any rule matches.
        :type allowlist: ObservabilityPipelineClientIdentityAllowlist
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.observability_pipeline_client_identity_with_allowlist_file import (
            ObservabilityPipelineClientIdentityWithAllowlistFile,
        )
        from datadog_api_client.v2.model.observability_pipeline_client_identity_with_inline_allowlist import (
            ObservabilityPipelineClientIdentityWithInlineAllowlist,
        )

        return {
            "oneOf": [
                ObservabilityPipelineClientIdentityWithAllowlistFile,
                ObservabilityPipelineClientIdentityWithInlineAllowlist,
            ],
        }
