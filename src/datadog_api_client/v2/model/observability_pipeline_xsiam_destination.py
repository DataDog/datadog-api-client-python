# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
    from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_compression import (
        ObservabilityPipelineXsiamDestinationCompression,
    )
    from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_encoding import (
        ObservabilityPipelineXsiamDestinationEncoding,
    )
    from datadog_api_client.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
    from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_type import (
        ObservabilityPipelineXsiamDestinationType,
    )
    from datadog_api_client.v2.model.observability_pipeline_disk_buffer_options import (
        ObservabilityPipelineDiskBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_options import (
        ObservabilityPipelineMemoryBufferOptions,
    )
    from datadog_api_client.v2.model.observability_pipeline_memory_buffer_size_options import (
        ObservabilityPipelineMemoryBufferSizeOptions,
    )


class ObservabilityPipelineXsiamDestination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_buffer_options import ObservabilityPipelineBufferOptions
        from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_compression import (
            ObservabilityPipelineXsiamDestinationCompression,
        )
        from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_encoding import (
            ObservabilityPipelineXsiamDestinationEncoding,
        )
        from datadog_api_client.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
        from datadog_api_client.v2.model.observability_pipeline_xsiam_destination_type import (
            ObservabilityPipelineXsiamDestinationType,
        )

        return {
            "buffer": (ObservabilityPipelineBufferOptions,),
            "compression": (ObservabilityPipelineXsiamDestinationCompression,),
            "default_source_identifier": (str,),
            "encoding": (ObservabilityPipelineXsiamDestinationEncoding,),
            "endpoint_url_key": (str,),
            "id": (str,),
            "inputs": ([str],),
            "source_identifier_field": (str,),
            "tls": (ObservabilityPipelineTls,),
            "token_key": (str,),
            "type": (ObservabilityPipelineXsiamDestinationType,),
        }

    attribute_map = {
        "buffer": "buffer",
        "compression": "compression",
        "default_source_identifier": "default_source_identifier",
        "encoding": "encoding",
        "endpoint_url_key": "endpoint_url_key",
        "id": "id",
        "inputs": "inputs",
        "source_identifier_field": "source_identifier_field",
        "tls": "tls",
        "token_key": "token_key",
        "type": "type",
    }

    def __init__(
        self_,
        encoding: ObservabilityPipelineXsiamDestinationEncoding,
        id: str,
        inputs: List[str],
        source_identifier_field: str,
        type: ObservabilityPipelineXsiamDestinationType,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        compression: Union[ObservabilityPipelineXsiamDestinationCompression, UnsetType] = unset,
        default_source_identifier: Union[str, UnsetType] = unset,
        endpoint_url_key: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineTls, UnsetType] = unset,
        token_key: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``xsiam`` destination sends logs to Palo Alto Cortex XSIAM through its HTTP collector.

        **Supported pipeline types:** logs

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param compression: Compression configuration for log events. Supports ``gzip`` and ``zlib``.
        :type compression: ObservabilityPipelineXsiamDestinationCompression, optional

        :param default_source_identifier: XSIAM source identifier used when the event field set in ``source_identifier_field`` is absent.
            Use it when the incoming logs belong to one known source type.
        :type default_source_identifier: str, optional

        :param encoding: Encoding format for log events.
        :type encoding: ObservabilityPipelineXsiamDestinationEncoding

        :param endpoint_url_key: Name of the environment variable or secret that holds the XSIAM HTTP collector endpoint URL.
        :type endpoint_url_key: str, optional

        :param id: The unique identifier for this component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param source_identifier_field: The name of the event field that holds the XSIAM source identifier.
            Its value is sent in the ``Source-Identifier`` HTTP header of each request.
        :type source_identifier_field: str

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineTls, optional

        :param token_key: Name of the environment variable or secret that holds the XSIAM authentication token.
        :type token_key: str, optional

        :param type: The destination type. The value should always be ``xsiam``.
        :type type: ObservabilityPipelineXsiamDestinationType
        """
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if compression is not unset:
            kwargs["compression"] = compression
        if default_source_identifier is not unset:
            kwargs["default_source_identifier"] = default_source_identifier
        if endpoint_url_key is not unset:
            kwargs["endpoint_url_key"] = endpoint_url_key
        if tls is not unset:
            kwargs["tls"] = tls
        if token_key is not unset:
            kwargs["token_key"] = token_key
        super().__init__(kwargs)

        self_.encoding = encoding
        self_.id = id
        self_.inputs = inputs
        self_.source_identifier_field = source_identifier_field
        self_.type = type
