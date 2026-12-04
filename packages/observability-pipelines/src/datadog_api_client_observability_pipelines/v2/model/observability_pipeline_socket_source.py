# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing import (
        ObservabilityPipelineSocketSourceFraming,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_mode import (
        ObservabilityPipelineSocketSourceMode,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_mtls_server_tls import (
        ObservabilityPipelineMtlsServerTls,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_type import (
        ObservabilityPipelineSocketSourceType,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing_newline_delimited import (
        ObservabilityPipelineSocketSourceFramingNewlineDelimited,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing_bytes import (
        ObservabilityPipelineSocketSourceFramingBytes,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing_character_delimited import (
        ObservabilityPipelineSocketSourceFramingCharacterDelimited,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing_octet_counting import (
        ObservabilityPipelineSocketSourceFramingOctetCounting,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing_chunked_gelf import (
        ObservabilityPipelineSocketSourceFramingChunkedGelf,
    )


class ObservabilityPipelineSocketSource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_framing import (
            ObservabilityPipelineSocketSourceFraming,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_mode import (
            ObservabilityPipelineSocketSourceMode,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_mtls_server_tls import (
            ObservabilityPipelineMtlsServerTls,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_socket_source_type import (
            ObservabilityPipelineSocketSourceType,
        )

        return {
            "address_key": (str,),
            "framing": (ObservabilityPipelineSocketSourceFraming,),
            "id": (str,),
            "mode": (ObservabilityPipelineSocketSourceMode,),
            "tls": (ObservabilityPipelineMtlsServerTls,),
            "type": (ObservabilityPipelineSocketSourceType,),
        }

    attribute_map = {
        "address_key": "address_key",
        "framing": "framing",
        "id": "id",
        "mode": "mode",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        framing: Union[
            ObservabilityPipelineSocketSourceFraming,
            ObservabilityPipelineSocketSourceFramingNewlineDelimited,
            ObservabilityPipelineSocketSourceFramingBytes,
            ObservabilityPipelineSocketSourceFramingCharacterDelimited,
            ObservabilityPipelineSocketSourceFramingOctetCounting,
            ObservabilityPipelineSocketSourceFramingChunkedGelf,
        ],
        id: str,
        mode: ObservabilityPipelineSocketSourceMode,
        type: ObservabilityPipelineSocketSourceType,
        address_key: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineMtlsServerTls, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``socket`` source ingests logs over TCP or UDP.

        **Supported pipeline types:** logs

        :param address_key: Name of the environment variable or secret that holds the listen address for the socket.
        :type address_key: str, optional

        :param framing: Framing method configuration for the socket source.
        :type framing: ObservabilityPipelineSocketSourceFraming

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param mode: Protocol used to receive logs.
        :type mode: ObservabilityPipelineSocketSourceMode

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external connecting clients.
        :type tls: ObservabilityPipelineMtlsServerTls, optional

        :param type: The source type. The value should always be ``socket``.
        :type type: ObservabilityPipelineSocketSourceType
        """
        if address_key is not unset:
            kwargs["address_key"] = address_key
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.framing = framing
        self_.id = id
        self_.mode = mode
        self_.type = type
