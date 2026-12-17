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
    from datadog_api_client.v2.model.observability_pipeline_opentelemetry_source_http import (
        ObservabilityPipelineOpentelemetrySourceHttp,
    )
    from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
        ObservabilityPipelineMtlsServerTlsWithClientIdentity,
    )
    from datadog_api_client.v2.model.observability_pipeline_opentelemetry_source_type import (
        ObservabilityPipelineOpentelemetrySourceType,
    )


class ObservabilityPipelineOpentelemetrySource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_opentelemetry_source_http import (
            ObservabilityPipelineOpentelemetrySourceHttp,
        )
        from datadog_api_client.v2.model.observability_pipeline_mtls_server_tls_with_client_identity import (
            ObservabilityPipelineMtlsServerTlsWithClientIdentity,
        )
        from datadog_api_client.v2.model.observability_pipeline_opentelemetry_source_type import (
            ObservabilityPipelineOpentelemetrySourceType,
        )

        return {
            "grpc_address_key": (str,),
            "http": (ObservabilityPipelineOpentelemetrySourceHttp,),
            "http_address_key": (str,),
            "id": (str,),
            "tls": (ObservabilityPipelineMtlsServerTlsWithClientIdentity,),
            "type": (ObservabilityPipelineOpentelemetrySourceType,),
        }

    attribute_map = {
        "grpc_address_key": "grpc_address_key",
        "http": "http",
        "http_address_key": "http_address_key",
        "id": "id",
        "tls": "tls",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: ObservabilityPipelineOpentelemetrySourceType,
        grpc_address_key: Union[str, UnsetType] = unset,
        http: Union[ObservabilityPipelineOpentelemetrySourceHttp, UnsetType] = unset,
        http_address_key: Union[str, UnsetType] = unset,
        tls: Union[ObservabilityPipelineMtlsServerTlsWithClientIdentity, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``opentelemetry`` source receives telemetry data using the OpenTelemetry Protocol (OTLP) over gRPC and HTTP.

        **Supported pipeline types:** logs, metrics, traces

        :param grpc_address_key: Environment variable name containing the gRPC server address for receiving OTLP data. Must be a valid environment variable name (alphanumeric characters and underscores only).
        :type grpc_address_key: str, optional

        :param http: Settings for the HTTP listener of the ``opentelemetry`` source. Only supported in logs pipelines;
            does not apply to OTLP over gRPC. Requires Observability Pipelines Worker 2.27.0 or later.
        :type http: ObservabilityPipelineOpentelemetrySourceHttp, optional

        :param http_address_key: Environment variable name containing the HTTP server address for receiving OTLP data. Must be a valid environment variable name (alphanumeric characters and underscores only).
        :type http_address_key: str, optional

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param tls: Configuration for enabling TLS encryption between the pipeline component and external connecting clients, or mutual TLS when ``verify_certificate`` is ``true``. Mutual TLS also enables an optional allowlist of client certificate identities.
        :type tls: ObservabilityPipelineMtlsServerTlsWithClientIdentity, optional

        :param type: The source type. The value should always be ``opentelemetry``.
        :type type: ObservabilityPipelineOpentelemetrySourceType
        """
        if grpc_address_key is not unset:
            kwargs["grpc_address_key"] = grpc_address_key
        if http is not unset:
            kwargs["http"] = http
        if http_address_key is not unset:
            kwargs["http_address_key"] = http_address_key
        if tls is not unset:
            kwargs["tls"] = tls
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
