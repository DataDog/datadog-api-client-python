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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_encoding import (
        ObservabilityPipelineSplunkHecDestinationEncoding,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_endpoint_target import (
        ObservabilityPipelineSplunkHecDestinationEndpointTarget,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_token_strategy import (
        ObservabilityPipelineSplunkHecDestinationTokenStrategy,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_type import (
        ObservabilityPipelineSplunkHecDestinationType,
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


class ObservabilityPipelineSplunkHecDestination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
            ObservabilityPipelineBufferOptions,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_encoding import (
            ObservabilityPipelineSplunkHecDestinationEncoding,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_endpoint_target import (
            ObservabilityPipelineSplunkHecDestinationEndpointTarget,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_token_strategy import (
            ObservabilityPipelineSplunkHecDestinationTokenStrategy,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_splunk_hec_destination_type import (
            ObservabilityPipelineSplunkHecDestinationType,
        )

        return {
            "auto_extract_timestamp": (bool,),
            "buffer": (ObservabilityPipelineBufferOptions,),
            "encoding": (ObservabilityPipelineSplunkHecDestinationEncoding,),
            "endpoint_target": (ObservabilityPipelineSplunkHecDestinationEndpointTarget,),
            "endpoint_url_key": (str,),
            "id": (str,),
            "index": (str,),
            "indexed_fields": ([str],),
            "inputs": ([str],),
            "sourcetype": (str,),
            "token_key": (str,),
            "token_strategy": (ObservabilityPipelineSplunkHecDestinationTokenStrategy,),
            "type": (ObservabilityPipelineSplunkHecDestinationType,),
        }

    attribute_map = {
        "auto_extract_timestamp": "auto_extract_timestamp",
        "buffer": "buffer",
        "encoding": "encoding",
        "endpoint_target": "endpoint_target",
        "endpoint_url_key": "endpoint_url_key",
        "id": "id",
        "index": "index",
        "indexed_fields": "indexed_fields",
        "inputs": "inputs",
        "sourcetype": "sourcetype",
        "token_key": "token_key",
        "token_strategy": "token_strategy",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        inputs: List[str],
        type: ObservabilityPipelineSplunkHecDestinationType,
        auto_extract_timestamp: Union[bool, UnsetType] = unset,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        encoding: Union[ObservabilityPipelineSplunkHecDestinationEncoding, UnsetType] = unset,
        endpoint_target: Union[ObservabilityPipelineSplunkHecDestinationEndpointTarget, UnsetType] = unset,
        endpoint_url_key: Union[str, UnsetType] = unset,
        index: Union[str, UnsetType] = unset,
        indexed_fields: Union[List[str], UnsetType] = unset,
        sourcetype: Union[str, UnsetType] = unset,
        token_key: Union[str, UnsetType] = unset,
        token_strategy: Union[ObservabilityPipelineSplunkHecDestinationTokenStrategy, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``splunk_hec`` destination forwards logs to Splunk using the HTTP Event Collector (HEC).

        **Supported pipeline types:** logs

        :param auto_extract_timestamp: If ``true`` , Splunk tries to extract timestamps from incoming log events.
            If ``false`` , Splunk assigns the time the event was received.
            Only applies when ``endpoint_target`` is ``event`` ; cannot be ``true`` when ``endpoint_target`` is ``raw``.
        :type auto_extract_timestamp: bool, optional

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param encoding: Encoding format for log events.
        :type encoding: ObservabilityPipelineSplunkHecDestinationEncoding, optional

        :param endpoint_target: The Splunk HEC endpoint to send events to. Use ``event`` to send structured events to the ``/event`` endpoint, or ``raw`` to send the raw message to the ``/raw`` endpoint.
        :type endpoint_target: ObservabilityPipelineSplunkHecDestinationEndpointTarget, optional

        :param endpoint_url_key: Name of the environment variable or secret that holds the Splunk HEC endpoint URL.
        :type endpoint_url_key: str, optional

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param index: Optional name of the Splunk index where logs are written.
        :type index: str, optional

        :param indexed_fields: List of log field names to send as indexed fields to Splunk HEC. Available only when ``encoding`` is ``json``.
        :type indexed_fields: [str], optional

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param sourcetype: The Splunk sourcetype to assign to log events.
        :type sourcetype: str, optional

        :param token_key: Name of the environment variable or secret that holds the Splunk HEC token.
        :type token_key: str, optional

        :param token_strategy: Controls how the Splunk HEC token is supplied. Use ``custom`` to provide a token with ``token_key`` , or ``from_source`` to forward the token received from an upstream Splunk HEC source.
        :type token_strategy: ObservabilityPipelineSplunkHecDestinationTokenStrategy, optional

        :param type: The destination type. Always ``splunk_hec``.
        :type type: ObservabilityPipelineSplunkHecDestinationType
        """
        if auto_extract_timestamp is not unset:
            kwargs["auto_extract_timestamp"] = auto_extract_timestamp
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if encoding is not unset:
            kwargs["encoding"] = encoding
        if endpoint_target is not unset:
            kwargs["endpoint_target"] = endpoint_target
        if endpoint_url_key is not unset:
            kwargs["endpoint_url_key"] = endpoint_url_key
        if index is not unset:
            kwargs["index"] = index
        if indexed_fields is not unset:
            kwargs["indexed_fields"] = indexed_fields
        if sourcetype is not unset:
            kwargs["sourcetype"] = sourcetype
        if token_key is not unset:
            kwargs["token_key"] = token_key
        if token_strategy is not unset:
            kwargs["token_strategy"] = token_strategy
        super().__init__(kwargs)

        self_.id = id
        self_.inputs = inputs
        self_.type = type
