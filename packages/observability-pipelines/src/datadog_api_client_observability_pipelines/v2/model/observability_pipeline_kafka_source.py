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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_librdkafka_option import (
        ObservabilityPipelineKafkaLibrdkafkaOption,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_sasl import (
        ObservabilityPipelineKafkaSasl,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_tls import ObservabilityPipelineTls
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_source_type import (
        ObservabilityPipelineKafkaSourceType,
    )


class ObservabilityPipelineKafkaSource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_librdkafka_option import (
            ObservabilityPipelineKafkaLibrdkafkaOption,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_sasl import (
            ObservabilityPipelineKafkaSasl,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_tls import (
            ObservabilityPipelineTls,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_kafka_source_type import (
            ObservabilityPipelineKafkaSourceType,
        )

        return {
            "bootstrap_servers_key": (str,),
            "group_id": (str,),
            "id": (str,),
            "librdkafka_options": ([ObservabilityPipelineKafkaLibrdkafkaOption],),
            "sasl": (ObservabilityPipelineKafkaSasl,),
            "tls": (ObservabilityPipelineTls,),
            "topics": ([str],),
            "type": (ObservabilityPipelineKafkaSourceType,),
        }

    attribute_map = {
        "bootstrap_servers_key": "bootstrap_servers_key",
        "group_id": "group_id",
        "id": "id",
        "librdkafka_options": "librdkafka_options",
        "sasl": "sasl",
        "tls": "tls",
        "topics": "topics",
        "type": "type",
    }

    def __init__(
        self_,
        group_id: str,
        id: str,
        topics: List[str],
        type: ObservabilityPipelineKafkaSourceType,
        bootstrap_servers_key: Union[str, UnsetType] = unset,
        librdkafka_options: Union[List[ObservabilityPipelineKafkaLibrdkafkaOption], UnsetType] = unset,
        sasl: Union[ObservabilityPipelineKafkaSasl, UnsetType] = unset,
        tls: Union[ObservabilityPipelineTls, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``kafka`` source ingests data from Apache Kafka topics.

        **Supported pipeline types:** logs

        :param bootstrap_servers_key: Name of the environment variable or secret that holds the Kafka bootstrap servers list.
        :type bootstrap_servers_key: str, optional

        :param group_id: Consumer group ID used by the Kafka client.
        :type group_id: str

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param librdkafka_options: Optional list of advanced Kafka client configuration options, defined as key-value pairs.
        :type librdkafka_options: [ObservabilityPipelineKafkaLibrdkafkaOption], optional

        :param sasl: Specifies the SASL mechanism for authenticating with a Kafka cluster.
        :type sasl: ObservabilityPipelineKafkaSasl, optional

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external services.
        :type tls: ObservabilityPipelineTls, optional

        :param topics: A list of Kafka topic names to subscribe to. The source ingests messages from each topic specified.
        :type topics: [str]

        :param type: The source type. The value should always be ``kafka``.
        :type type: ObservabilityPipelineKafkaSourceType
        """
        if bootstrap_servers_key is not unset:
            kwargs["bootstrap_servers_key"] = bootstrap_servers_key
        if librdkafka_options is not unset:
            kwargs["librdkafka_options"] = librdkafka_options
        if sasl is not unset:
            kwargs["sasl"] = sasl
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.group_id = group_id
        self_.id = id
        self_.topics = topics
        self_.type = type
