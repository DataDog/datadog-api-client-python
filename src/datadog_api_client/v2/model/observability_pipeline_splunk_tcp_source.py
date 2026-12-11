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
    from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
        ObservabilityPipelineMtlsServerTlsWithClientIdentity,
    )
    from datadog_api_client.v2.model.observability_pipeline_splunk_tcp_source_type import (
        ObservabilityPipelineSplunkTcpSourceType,
    )


class ObservabilityPipelineSplunkTcpSource(ModelNormal):
    validations = {
        "max_connection_duration_secs": {
            "inclusive_maximum": 9007199254740991,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
            ObservabilityPipelineMtlsServerTlsWithClientIdentity,
        )
        from datadog_api_client.v2.model.observability_pipeline_splunk_tcp_source_type import (
            ObservabilityPipelineSplunkTcpSourceType,
        )

        return {
            "address_key": (str,),
            "id": (str,),
            "max_connection_duration_secs": (int,),
            "tls": (ObservabilityPipelineMtlsServerTlsWithClientIdentity,),
            "type": (ObservabilityPipelineSplunkTcpSourceType,),
        }

    attribute_map = {
        "address_key": "address_key",
        "id": "id",
        "max_connection_duration_secs": "max_connection_duration_secs",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ObservabilityPipelineSplunkTcpSourceType,
        address_key: Union[str, UnsetType] = unset,
        max_connection_duration_secs: Union[int, UnsetType] = unset,
        tls: Union[ObservabilityPipelineMtlsServerTlsWithClientIdentity, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``splunk_tcp`` source receives logs from a Splunk Universal Forwarder over TCP.
        TLS is supported for secure transmission.

        **Supported pipeline types:** logs

        :param address_key: Name of the environment variable or secret that holds the listen address for the Splunk TCP receiver.
        :type address_key: str, optional

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param max_connection_duration_secs: Maximum duration, in seconds, that a connection can remain open before it is closed. When unset, connections can remain open indefinitely. With ``tls.client_identity`` set, it defaults to 300 seconds instead and must be between 30 and 86400 seconds.
        :type max_connection_duration_secs: int, optional

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external connecting clients, or mutual TLS when ``verify_certificate`` is ``true``. Mutual TLS also enables an optional allowlist of client certificate identities.
        :type tls: ObservabilityPipelineMtlsServerTlsWithClientIdentity, optional

        :param type: The source type. Always ``splunk_tcp``.
        :type type: ObservabilityPipelineSplunkTcpSourceType
        """
        if address_key is not unset:
            kwargs["address_key"] = address_key
        if max_connection_duration_secs is not unset:
            kwargs["max_connection_duration_secs"] = max_connection_duration_secs
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
