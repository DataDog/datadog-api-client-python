# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


class AiGatewayBudgetUpdateTags(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return (str,)

    def __init__(self_, **kwargs):
        """
        Replaces all scope tags of a budget without a selector. An empty object clears them. Omit to keep the
        current tags. Keys must be nonempty and at most 256 characters, and reserved metadata keys are rejected.
        """
        super().__init__(kwargs)
