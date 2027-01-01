# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class NetworkSankeyQueryDataSource(ModelSimple):
    """
    Network data sources, used in NDM and CNM products respectively

    :param value: Must be one of ["network", "network_device_flows"].
    :type value: str
    """

    allowed_values = {
        "network",
        "network_device_flows",
    }
    NETWORK: ClassVar["NetworkSankeyQueryDataSource"]
    NETWORK_DEVICE_FLOWS: ClassVar["NetworkSankeyQueryDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


NetworkSankeyQueryDataSource.NETWORK = NetworkSankeyQueryDataSource("network")
NetworkSankeyQueryDataSource.NETWORK_DEVICE_FLOWS = NetworkSankeyQueryDataSource("network_device_flows")
