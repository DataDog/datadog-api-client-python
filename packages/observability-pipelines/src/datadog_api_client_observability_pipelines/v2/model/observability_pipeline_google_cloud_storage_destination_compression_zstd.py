# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_cloud_storage_destination_compression_zstd_type import (
        ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstdType,
    )


class ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstd(ModelNormal):
    validations = {
        "level": {
            "inclusive_maximum": 21,
            "inclusive_minimum": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_google_cloud_storage_destination_compression_zstd_type import (
            ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstdType,
        )

        return {
            "algorithm": (ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstdType,),
            "level": (int,),
        }

    attribute_map = {
        "algorithm": "algorithm",
        "level": "level",
    }

    def __init__(
        self_, algorithm: ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstdType, level: int, **kwargs
    ):
        """
        Zstd compression.

        :param algorithm: The compression type. Always ``zstd``.
        :type algorithm: ObservabilityPipelineGoogleCloudStorageDestinationCompressionZstdType

        :param level: Zstd compression level. Valid values range from ``1`` to ``21``.
        :type level: int
        """
        super().__init__(kwargs)

        self_.algorithm = algorithm
        self_.level = level
