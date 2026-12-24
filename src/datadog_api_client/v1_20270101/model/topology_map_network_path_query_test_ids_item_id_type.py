# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TopologyMapNetworkPathQueryTestIdsItemIdType(ModelSimple):
    """
    Topology Map Network Path Query Test Ids Item Id Type.

    :param value: Must be one of ["test_id", "test_config_id", "test_result_id", "on_demand_task_id"].
    :type value: str
    """

    allowed_values = {
        "test_id",
        "test_config_id",
        "test_result_id",
        "on_demand_task_id",
    }
    TEST_ID: ClassVar["TopologyMapNetworkPathQueryTestIdsItemIdType"]
    TEST_CONFIG_ID: ClassVar["TopologyMapNetworkPathQueryTestIdsItemIdType"]
    TEST_RESULT_ID: ClassVar["TopologyMapNetworkPathQueryTestIdsItemIdType"]
    ON_DEMAND_TASK_ID: ClassVar["TopologyMapNetworkPathQueryTestIdsItemIdType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TopologyMapNetworkPathQueryTestIdsItemIdType.TEST_ID = TopologyMapNetworkPathQueryTestIdsItemIdType("test_id")
TopologyMapNetworkPathQueryTestIdsItemIdType.TEST_CONFIG_ID = TopologyMapNetworkPathQueryTestIdsItemIdType(
    "test_config_id"
)
TopologyMapNetworkPathQueryTestIdsItemIdType.TEST_RESULT_ID = TopologyMapNetworkPathQueryTestIdsItemIdType(
    "test_result_id"
)
TopologyMapNetworkPathQueryTestIdsItemIdType.ON_DEMAND_TASK_ID = TopologyMapNetworkPathQueryTestIdsItemIdType(
    "on_demand_task_id"
)
