# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineClickhouseDestinationCompression(ModelComposed):
    def __init__(self, **kwargs):
        """
        Compression setting for outbound HTTP requests to ClickHouse.
        Can be specified as a shorthand string ( ``"gzip"`` or ``"none"`` ) or as an object
        with an ``algorithm`` field and an optional ``level`` (gzip only, 1–9).

        :param algorithm: The compression algorithm applied to outbound HTTP requests.
        :type algorithm: ObservabilityPipelineClickhouseDestinationCompressionAlgorithm

        :param level: Compression level (1–9). Only applicable when `algorithm` is `gzip`.
        :type level: int, optional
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
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_clickhouse_destination_compression_object import (
            ObservabilityPipelineClickhouseDestinationCompressionObject,
        )

        return {
            "oneOf": [
                str,
                ObservabilityPipelineClickhouseDestinationCompressionObject,
            ],
        }
