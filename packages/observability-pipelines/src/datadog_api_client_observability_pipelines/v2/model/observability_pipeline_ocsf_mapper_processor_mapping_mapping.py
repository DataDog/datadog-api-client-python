# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineOcsfMapperProcessorMappingMapping(ModelComposed):
    def __init__(self, **kwargs):
        """
        Defines a single mapping rule for transforming logs into the OCSF schema.

        :param mapping: A list of field mapping rules for transforming log fields to OCSF schema fields.
        :type mapping: [ObservabilityPipelineOcsfMappingCustomFieldMapping]

        :param metadata: Metadata for the custom OCSF mapping.
        :type metadata: ObservabilityPipelineOcsfMappingCustomMetadata

        :param version: The version of the custom mapping configuration.
        :type version: int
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
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_ocsf_mapping_custom import (
            ObservabilityPipelineOcsfMappingCustom,
        )

        return {
            "oneOf": [
                str,
                ObservabilityPipelineOcsfMappingCustom,
            ],
        }
