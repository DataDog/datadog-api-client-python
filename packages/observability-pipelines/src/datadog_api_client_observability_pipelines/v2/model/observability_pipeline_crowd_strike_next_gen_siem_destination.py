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
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
        ObservabilityPipelineBufferOptions,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_compression import (
        ObservabilityPipelineCrowdStrikeNextGenSiemDestinationCompression,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_encoding import (
        ObservabilityPipelineCrowdStrikeNextGenSiemDestinationEncoding,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_type import (
        ObservabilityPipelineCrowdStrikeNextGenSiemDestinationType,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_disk_buffer_options import (
        ObservabilityPipelineDiskBufferOptions,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_memory_buffer_options import (
        ObservabilityPipelineMemoryBufferOptions,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_memory_buffer_size_options import (
        ObservabilityPipelineMemoryBufferSizeOptions,
    )


class ObservabilityPipelineCrowdStrikeNextGenSiemDestination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
            ObservabilityPipelineBufferOptions,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_compression import (
            ObservabilityPipelineCrowdStrikeNextGenSiemDestinationCompression,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_encoding import (
            ObservabilityPipelineCrowdStrikeNextGenSiemDestinationEncoding,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_tls import (
            ObservabilityPipelineTls,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_crowd_strike_next_gen_siem_destination_type import (
            ObservabilityPipelineCrowdStrikeNextGenSiemDestinationType,
        )

        return {
            "buffer": (ObservabilityPipelineBufferOptions,),
            "compression": (ObservabilityPipelineCrowdStrikeNextGenSiemDestinationCompression,),
            "encoding": (ObservabilityPipelineCrowdStrikeNextGenSiemDestinationEncoding,),
            "endpoint_url_key": (str,),
            "id": (str,),
            "inputs": ([str],),
            "tls": (ObservabilityPipelineTls,),
            "token_key": (str,),
            "type": (ObservabilityPipelineCrowdStrikeNextGenSiemDestinationType,),
        }

    attribute_map = {
        "buffer": "buffer",
        "compression": "compression",
        "encoding": "encoding",
        "endpoint_url_key": "endpoint_url_key",
        "id": "id",
        "inputs": "inputs",
        "tls": "tls",
        "token_key": "token_key",
        "type": "type",
    }

    def __init__(
        self_,
        encoding: ObservabilityPipelineCrowdStrikeNextGenSiemDestinationEncoding,
        id: str,
        inputs: List[str],
        type: ObservabilityPipelineCrowdStrikeNextGenSiemDestinationType,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        compression: Union[ObservabilityPipelineCrowdStrikeNextGenSiemDestinationCompression, UnsetType] = unset,
        endpoint_url_key: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineTls, UnsetType] = unset,
        token_key: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``crowdstrike_next_gen_siem`` destination forwards logs to CrowdStrike Next Gen SIEM.

        **Supported pipeline types:** logs

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param compression: Compression configuration for log events.
        :type compression: ObservabilityPipelineCrowdStrikeNextGenSiemDestinationCompression, optional

        :param encoding: Encoding format for log events.
        :type encoding: ObservabilityPipelineCrowdStrikeNextGenSiemDestinationEncoding

        :param endpoint_url_key: Name of the environment variable or secret that holds the CrowdStrike endpoint URL.
        :type endpoint_url_key: str, optional

        :param id: The unique identifier for this component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineTls, optional

        :param token_key: Name of the environment variable or secret that holds the CrowdStrike API token.
        :type token_key: str, optional

        :param type: The destination type. The value should always be ``crowdstrike_next_gen_siem``.
        :type type: ObservabilityPipelineCrowdStrikeNextGenSiemDestinationType
        """
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if compression is not unset:
            kwargs["compression"] = compression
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
        self_.type = type
