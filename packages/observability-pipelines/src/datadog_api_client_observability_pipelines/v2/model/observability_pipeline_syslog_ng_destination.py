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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_client_tls import (
        ObservabilityPipelineClientTls,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_destination_type import (
        ObservabilityPipelineSyslogNgDestinationType,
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


class ObservabilityPipelineSyslogNgDestination(ModelNormal):
    validations = {
        "keepalive": {
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
            ObservabilityPipelineBufferOptions,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_client_tls import (
            ObservabilityPipelineClientTls,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_syslog_ng_destination_type import (
            ObservabilityPipelineSyslogNgDestinationType,
        )

        return {
            "buffer": (ObservabilityPipelineBufferOptions,),
            "endpoint_url_key": (str,),
            "id": (str,),
            "inputs": ([str],),
            "keepalive": (int,),
            "tls": (ObservabilityPipelineClientTls,),
            "type": (ObservabilityPipelineSyslogNgDestinationType,),
        }

    attribute_map = {
        "buffer": "buffer",
        "endpoint_url_key": "endpoint_url_key",
        "id": "id",
        "inputs": "inputs",
        "keepalive": "keepalive",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        inputs: List[str],
        type: ObservabilityPipelineSyslogNgDestinationType,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        endpoint_url_key: Union[str, UnsetType] = unset,
        keepalive: Union[int, UnsetType] = unset,
        tls: Union[ObservabilityPipelineClientTls, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``syslog_ng`` destination forwards logs to an external ``syslog-ng`` server over TCP or UDP using the syslog protocol.

        **Supported pipeline types:** logs

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param endpoint_url_key: Name of the environment variable or secret that holds the syslog-ng server endpoint URL.
        :type endpoint_url_key: str, optional

        :param id: The unique identifier for this component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param keepalive: Optional socket keepalive duration in milliseconds.
        :type keepalive: int, optional

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineClientTls, optional

        :param type: The destination type. The value should always be ``syslog_ng``.
        :type type: ObservabilityPipelineSyslogNgDestinationType
        """
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if endpoint_url_key is not unset:
            kwargs["endpoint_url_key"] = endpoint_url_key
        if keepalive is not unset:
            kwargs["keepalive"] = keepalive
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.id = id
        self_.inputs = inputs
        self_.type = type
