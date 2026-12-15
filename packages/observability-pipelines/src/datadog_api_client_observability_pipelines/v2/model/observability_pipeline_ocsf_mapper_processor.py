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
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapper_processor_mapping import (
        ObservabilityPipelineOcsfMapperProcessorMapping,
    )
    from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapper_processor_type import (
        ObservabilityPipelineOcsfMapperProcessorType,
    )


class ObservabilityPipelineOcsfMapperProcessor(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapper_processor_mapping import (
            ObservabilityPipelineOcsfMapperProcessorMapping,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapper_processor_type import (
            ObservabilityPipelineOcsfMapperProcessorType,
        )

        return {
            "display_name": (str,),
            "enabled": (bool,),
            "id": (str,),
            "include": (str,),
            "keep_unmatched": (bool,),
            "mappings": ([ObservabilityPipelineOcsfMapperProcessorMapping],),
            "type": (ObservabilityPipelineOcsfMapperProcessorType,),
        }

    attribute_map = {
        "display_name": "display_name",
        "enabled": "enabled",
        "id": "id",
        "include": "include",
        "keep_unmatched": "keep_unmatched",
        "mappings": "mappings",
        "type": "type",
    }

    def __init__(
        self_,
        enabled: bool,
        id: str,
        include: str,
        mappings: List[ObservabilityPipelineOcsfMapperProcessorMapping],
        type: ObservabilityPipelineOcsfMapperProcessorType,
        display_name: Union[str, UnsetType] = unset,
        keep_unmatched: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``ocsf_mapper`` processor transforms logs into the OCSF schema using a predefined mapping configuration.

        **Supported pipeline types:** logs

        :param display_name: The display name for a component.
        :type display_name: str, optional

        :param enabled: Indicates whether the processor is enabled.
        :type enabled: bool

        :param id: The unique identifier for this component. Used to reference this component in other parts of the pipeline.
        :type id: str

        :param include: A Datadog search query used to determine which logs this processor targets.
        :type include: str

        :param keep_unmatched: Whether to keep an event that does not match any of the mapping filters.
        :type keep_unmatched: bool, optional

        :param mappings: A list of mapping rules to convert events to the OCSF format.
        :type mappings: [ObservabilityPipelineOcsfMapperProcessorMapping]

        :param type: The processor type. The value should always be ``ocsf_mapper``.
        :type type: ObservabilityPipelineOcsfMapperProcessorType
        """
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if keep_unmatched is not unset:
            kwargs["keep_unmatched"] = keep_unmatched
        super().__init__(kwargs)

        self_.enabled = enabled
        self_.id = id
        self_.include = include
        self_.mappings = mappings
        self_.type = type
