# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.custom_topology_map_projection_dimensions_item import (
        CustomTopologyMapProjectionDimensionsItem,
    )
    from datadog_api_client.v1_20270101.model.custom_topology_map_projection_type import CustomTopologyMapProjectionType


class CustomTopologyMapProjection(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.custom_topology_map_projection_dimensions_item import (
            CustomTopologyMapProjectionDimensionsItem,
        )
        from datadog_api_client.v1_20270101.model.custom_topology_map_projection_type import (
            CustomTopologyMapProjectionType,
        )

        return {
            "dimensions": ([CustomTopologyMapProjectionDimensionsItem],),
            "type": (CustomTopologyMapProjectionType,),
        }

    attribute_map = {
        "dimensions": "dimensions",
        "type": "type",
    }

    def __init__(
        self_,
        dimensions: List[CustomTopologyMapProjectionDimensionsItem],
        type: CustomTopologyMapProjectionType,
        **kwargs,
    ):
        """
        Mappings from results to nodes.

        A result is a table; each row feeds data to one node.

        .. code-block::

           +-----------+
           | title     |
           | subtitle  |
           +-----------|
           | values[0] |
           | values[1] |
           | ...       |
           +-----------+

        Each 'dimension' of the projection is one of these slots in the node. (There
        is also an 'id' dimension, to join nodes across requests.)

        Each 'column' is the data column that feeds it.

        :param dimensions: Dimensions.
        :type dimensions: [CustomTopologyMapProjectionDimensionsItem]

        :param type: Type discriminator.
        :type type: CustomTopologyMapProjectionType
        """
        super().__init__(kwargs)

        self_.dimensions = dimensions
        self_.type = type
