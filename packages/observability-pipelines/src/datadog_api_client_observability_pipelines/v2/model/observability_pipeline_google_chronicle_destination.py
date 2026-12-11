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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_gcp_auth import (
        ObservabilityPipelineGcpAuth,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
        ObservabilityPipelineBufferOptions,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_chronicle_destination_encoding import (
        ObservabilityPipelineGoogleChronicleDestinationEncoding,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_chronicle_destination_type import (
        ObservabilityPipelineGoogleChronicleDestinationType,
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


class ObservabilityPipelineGoogleChronicleDestination(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_gcp_auth import (
            ObservabilityPipelineGcpAuth,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_buffer_options import (
            ObservabilityPipelineBufferOptions,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_chronicle_destination_encoding import (
            ObservabilityPipelineGoogleChronicleDestinationEncoding,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_chronicle_destination_type import (
            ObservabilityPipelineGoogleChronicleDestinationType,
        )

        return {
            "auth": (ObservabilityPipelineGcpAuth,),
            "buffer": (ObservabilityPipelineBufferOptions,),
            "customer_id": (str,),
            "encoding": (ObservabilityPipelineGoogleChronicleDestinationEncoding,),
            "endpoint_url_key": (str,),
            "id": (str,),
            "inputs": ([str],),
            "log_type": (str,),
            "type": (ObservabilityPipelineGoogleChronicleDestinationType,),
        }

    attribute_map = {
        "auth": "auth",
        "buffer": "buffer",
        "customer_id": "customer_id",
        "encoding": "encoding",
        "endpoint_url_key": "endpoint_url_key",
        "id": "id",
        "inputs": "inputs",
        "log_type": "log_type",
        "type": "type",
    }

    def __init__(
        self_,
        customer_id: str,
        id: str,
        inputs: List[str],
        type: ObservabilityPipelineGoogleChronicleDestinationType,
        auth: Union[ObservabilityPipelineGcpAuth, UnsetType] = unset,
        buffer: Union[
            ObservabilityPipelineBufferOptions,
            ObservabilityPipelineDiskBufferOptions,
            ObservabilityPipelineMemoryBufferOptions,
            ObservabilityPipelineMemoryBufferSizeOptions,
            UnsetType,
        ] = unset,
        encoding: Union[ObservabilityPipelineGoogleChronicleDestinationEncoding, UnsetType] = unset,
        endpoint_url_key: Union[str, UnsetType] = unset,
        log_type: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``google_chronicle`` destination sends logs to Google Chronicle.

        **Supported pipeline types:** logs

        :param auth: Google Cloud credentials used to authenticate with Google Cloud Storage.
        :type auth: ObservabilityPipelineGcpAuth, optional

        :param buffer: Configuration for buffer settings on destination components.
        :type buffer: ObservabilityPipelineBufferOptions, optional

        :param customer_id: The Google Chronicle customer ID.
        :type customer_id: str

        :param encoding: The encoding format for the logs sent to Chronicle.
        :type encoding: ObservabilityPipelineGoogleChronicleDestinationEncoding, optional

        :param endpoint_url_key: Name of the environment variable or secret that holds the Google Chronicle endpoint URL.
        :type endpoint_url_key: str, optional

        :param id: The unique identifier for this component.
        :type id: str

        :param inputs: A list of component IDs whose output is used as the ``input`` for this component.
        :type inputs: [str]

        :param log_type: The log type metadata associated with the Chronicle destination.
        :type log_type: str, optional

        :param type: The destination type. The value should always be ``google_chronicle``.
        :type type: ObservabilityPipelineGoogleChronicleDestinationType
        """
        if auth is not unset:
            kwargs["auth"] = auth
        if buffer is not unset:
            kwargs["buffer"] = buffer
        if encoding is not unset:
            kwargs["encoding"] = encoding
        if endpoint_url_key is not unset:
            kwargs["endpoint_url_key"] = endpoint_url_key
        if log_type is not unset:
            kwargs["log_type"] = log_type
        super().__init__(kwargs)

        self_.customer_id = customer_id
        self_.id = id
        self_.inputs = inputs
        self_.type = type
