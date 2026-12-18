# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.metric_server_filtering_rule_create_data import MetricServerFilteringRuleCreateData


class MetricServerFilteringRuleCreateRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_rule_create_data import (
            MetricServerFilteringRuleCreateData,
        )

        return {
            "data": (MetricServerFilteringRuleCreateData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: MetricServerFilteringRuleCreateData, **kwargs):
        """
        Server filtering rule create request.

        :param data: Server filtering rule create data.
        :type data: MetricServerFilteringRuleCreateData
        """
        super().__init__(kwargs)

        self_.data = data
