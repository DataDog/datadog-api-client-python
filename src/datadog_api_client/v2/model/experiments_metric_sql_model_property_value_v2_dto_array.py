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
    from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data import (
        ExperimentsMetricSQLModelPropertyValueV2DTOData,
    )


class ExperimentsMetricSQLModelPropertyValueV2DTOArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data import (
            ExperimentsMetricSQLModelPropertyValueV2DTOData,
        )

        return {
            "data": ([ExperimentsMetricSQLModelPropertyValueV2DTOData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[ExperimentsMetricSQLModelPropertyValueV2DTOData], **kwargs):
        """
        Known values of a metric SQL model property, most common first.

        :param data: Property values, most common first. Equal counts are sorted by value.
        :type data: [ExperimentsMetricSQLModelPropertyValueV2DTOData]
        """
        super().__init__(kwargs)

        self_.data = data
