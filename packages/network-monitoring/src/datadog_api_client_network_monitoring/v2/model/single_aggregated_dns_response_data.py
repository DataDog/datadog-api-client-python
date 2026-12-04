# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_network_monitoring.v2.model.single_aggregated_dns_response_data_attributes import (
        SingleAggregatedDnsResponseDataAttributes,
    )
    from datadog_api_client_network_monitoring.v2.model.single_aggregated_dns_response_data_type import (
        SingleAggregatedDnsResponseDataType,
    )


class SingleAggregatedDnsResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_network_monitoring.v2.model.single_aggregated_dns_response_data_attributes import (
            SingleAggregatedDnsResponseDataAttributes,
        )
        from datadog_api_client_network_monitoring.v2.model.single_aggregated_dns_response_data_type import (
            SingleAggregatedDnsResponseDataType,
        )

        return {
            "attributes": (SingleAggregatedDnsResponseDataAttributes,),
            "id": (str,),
            "type": (SingleAggregatedDnsResponseDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[SingleAggregatedDnsResponseDataAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[SingleAggregatedDnsResponseDataType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Object describing an aggregated DNS flow.

        :param attributes: Attributes for an aggregated DNS flow.
        :type attributes: SingleAggregatedDnsResponseDataAttributes, optional

        :param id: A unique identifier for the aggregated DNS traffic based on the group by values.
        :type id: str, optional

        :param type: Aggregated DNS resource type.
        :type type: SingleAggregatedDnsResponseDataType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
