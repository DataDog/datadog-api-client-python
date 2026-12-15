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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_file import (
        ObservabilityPipelineEnrichmentTableFile,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_geo_ip import (
        ObservabilityPipelineEnrichmentTableGeoIp,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_reference_table import (
        ObservabilityPipelineEnrichmentTableReferenceTable,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_processor_type import (
        ObservabilityPipelineEnrichmentTableProcessorType,
    )


class ObservabilityPipelineEnrichmentTableProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_file import (
            ObservabilityPipelineEnrichmentTableFile,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_geo_ip import (
            ObservabilityPipelineEnrichmentTableGeoIp,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_reference_table import (
            ObservabilityPipelineEnrichmentTableReferenceTable,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_enrichment_table_processor_type import (
            ObservabilityPipelineEnrichmentTableProcessorType,
        )

        return {
            "display_name": (str,),
            "enabled": (bool,),
            "file": (ObservabilityPipelineEnrichmentTableFile,),
            "geoip": (ObservabilityPipelineEnrichmentTableGeoIp,),
            "id": (str,),
            "include": (str,),
            "reference_table": (ObservabilityPipelineEnrichmentTableReferenceTable,),
            "target": (str,),
            "type": (ObservabilityPipelineEnrichmentTableProcessorType,),
        }

    attribute_map = {
        "display_name": "display_name",
        "enabled": "enabled",
        "file": "file",
        "geoip": "geoip",
        "id": "id",
        "include": "include",
        "reference_table": "reference_table",
        "target": "target",
        "type": "type",
    }

    def __init__(
        self_,
        enabled: bool,
        id: str,
        include: str,
        target: str,
        type: ObservabilityPipelineEnrichmentTableProcessorType,
        display_name: Union[str, UnsetType] = unset,
        file: Union[ObservabilityPipelineEnrichmentTableFile, UnsetType] = unset,
        geoip: Union[ObservabilityPipelineEnrichmentTableGeoIp, UnsetType] = unset,
        reference_table: Union[ObservabilityPipelineEnrichmentTableReferenceTable, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``enrichment_table`` processor enriches logs using a static CSV file, GeoIP database, or reference table. Exactly one of ``file`` , ``geoip`` , or ``reference_table`` must be configured.

        **Supported pipeline types:** logs

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param file: Defines a static enrichment table loaded from a CSV file.
        :type file: ObservabilityPipelineEnrichmentTableFile, optional

        :param geoip: Uses a GeoIP database to enrich logs based on an IP field.
        :type geoip: ObservabilityPipelineEnrichmentTableGeoIp, optional

        :param id: The unique identifier for this processor.
        :type id: str

        :param include: A Datadog search query used to determine which logs this processor targets.
        :type include: str

        :param reference_table: Uses a Datadog reference table to enrich logs.
        :type reference_table: ObservabilityPipelineEnrichmentTableReferenceTable, optional

        :param target: Path where enrichment results should be stored in the log.
        :type target: str

        :param type: The processor type. The value should always be ``enrichment_table``.
        :type type: ObservabilityPipelineEnrichmentTableProcessorType
        """
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if file is not unset:
            kwargs["file"] = file
        if geoip is not unset:
            kwargs["geoip"] = geoip
        if reference_table is not unset:
            kwargs["reference_table"] = reference_table
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.id = id
        self_.include = include
        self_.target = target
        self_.type = type
