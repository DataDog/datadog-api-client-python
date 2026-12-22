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
    from datadog_api_client.v2.model.metric_server_filtering_rule_create_attributes import (
        MetricServerFilteringRuleCreateAttributes,
    )
    from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType


class MetricServerFilteringRuleCreateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.metric_server_filtering_rule_create_attributes import (
            MetricServerFilteringRuleCreateAttributes,
        )
        from datadog_api_client.v2.model.metric_server_filtering_rule_type import MetricServerFilteringRuleType

        return {
            "attributes": (MetricServerFilteringRuleCreateAttributes,),
            "type": (MetricServerFilteringRuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_, attributes: MetricServerFilteringRuleCreateAttributes, type: MetricServerFilteringRuleType, **kwargs
    ):
        """
        Server filtering rule create data.

        :param attributes: Server filtering rule create attributes.
        :type attributes: MetricServerFilteringRuleCreateAttributes

        :param type: Server filtering rule resource type.
        :type type: MetricServerFilteringRuleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
