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
    from datadog_api_client.v1_20270101.model.scatterplot_projection_dimensions_item import (
        ScatterplotProjectionDimensionsItem,
    )
    from datadog_api_client.v1_20270101.model.scatterplot_projection_type import ScatterplotProjectionType


class ScatterplotProjection(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.scatterplot_projection_dimensions_item import (
            ScatterplotProjectionDimensionsItem,
        )
        from datadog_api_client.v1_20270101.model.scatterplot_projection_type import ScatterplotProjectionType

        return {
            "dimensions": ([ScatterplotProjectionDimensionsItem],),
            "type": (ScatterplotProjectionType,),
        }

    attribute_map = {
        "dimensions": "dimensions",
        "type": "type",
    }

    def __init__(
        self_, dimensions: List[ScatterplotProjectionDimensionsItem], type: ScatterplotProjectionType, **kwargs
    ):
        """
        Determines the mapping of dataset dimensions to a scatterplot dimension.

        For example:
         type: 'scatterplot',
         dimensions: [
             {column: 'service', dimension: 'group'},
             {column: 'rows_count', dimension: 'x'},
             {column: 'queryDuration', dimension: 'y'},
         ]

        :param dimensions: Dimensions.
        :type dimensions: [ScatterplotProjectionDimensionsItem]

        :param type: Type discriminator.
        :type type: ScatterplotProjectionType
        """
        super().__init__(kwargs)

        self_.dimensions = dimensions
        self_.type = type
