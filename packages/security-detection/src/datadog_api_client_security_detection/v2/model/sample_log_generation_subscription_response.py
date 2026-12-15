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
    from datadog_api_client_security_detection.v2.model.sample_log_generation_subscription_data import (
        SampleLogGenerationSubscriptionData,
    )


class SampleLogGenerationSubscriptionResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.sample_log_generation_subscription_data import (
            SampleLogGenerationSubscriptionData,
        )

        return {
            "data": (SampleLogGenerationSubscriptionData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SampleLogGenerationSubscriptionData, **kwargs):
        """
        Response containing a single sample log generation subscription.

        :param data: A sample log generation subscription.
        :type data: SampleLogGenerationSubscriptionData
        """
        super().__init__(kwargs)

        self_.data = data
