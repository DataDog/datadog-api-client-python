# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelComposed,
    cached_property,
)


class ObservabilityPipelineSensitiveDataScannerProcessorAction(ModelComposed):
    def __init__(self, **kwargs):
        """
        Defines what action to take when sensitive data is matched.

        :param action: Action type that completely replaces the matched sensitive data with a fixed replacement string to remove all visibility.
        :type action: ObservabilityPipelineSensitiveDataScannerProcessorActionRedactAction

        :param options: Configuration for fully redacting sensitive data.
        :type options: ObservabilityPipelineSensitiveDataScannerProcessorActionRedactOptions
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
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_action_redact import (
            ObservabilityPipelineSensitiveDataScannerProcessorActionRedact,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_action_hash import (
            ObservabilityPipelineSensitiveDataScannerProcessorActionHash,
        )
        from datadog_api_client_observability_pipelines.v2.model.observability_pipeline_sensitive_data_scanner_processor_action_partial_redact import (
            ObservabilityPipelineSensitiveDataScannerProcessorActionPartialRedact,
        )

        return {
            "oneOf": [
                ObservabilityPipelineSensitiveDataScannerProcessorActionRedact,
                ObservabilityPipelineSensitiveDataScannerProcessorActionHash,
                ObservabilityPipelineSensitiveDataScannerProcessorActionPartialRedact,
            ],
        }
