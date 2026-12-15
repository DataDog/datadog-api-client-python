# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineQuotaProcessorOverflowAction(ModelSimple):
    """
    The action to take when the quota or bucket limit is exceeded. Options:
        - `drop`: Drop the event.
        - `no_action`: Let the event pass through.
        - `overflow_routing`: Route to an overflow destination.

        When `overflow_routing` is used, there must be a destination whose `inputs` reference this processor with the `<processor-id>.overflow_events` suffix to route the overflowing events. Only the following destination types support overflow inputs: `amazon_s3_generic`, `amazon_s3`, `google_cloud_storage`, and `azure_storage`.

    :param value: Must be one of ["drop", "no_action", "overflow_routing"].
    :type value: str
    """

    allowed_values = {
        "drop",
        "no_action",
        "overflow_routing",
    }
    DROP: ClassVar["ObservabilityPipelineQuotaProcessorOverflowAction"]
    NO_ACTION: ClassVar["ObservabilityPipelineQuotaProcessorOverflowAction"]
    OVERFLOW_ROUTING: ClassVar["ObservabilityPipelineQuotaProcessorOverflowAction"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineQuotaProcessorOverflowAction.DROP = ObservabilityPipelineQuotaProcessorOverflowAction("drop")
ObservabilityPipelineQuotaProcessorOverflowAction.NO_ACTION = ObservabilityPipelineQuotaProcessorOverflowAction(
    "no_action"
)
ObservabilityPipelineQuotaProcessorOverflowAction.OVERFLOW_ROUTING = ObservabilityPipelineQuotaProcessorOverflowAction(
    "overflow_routing"
)
