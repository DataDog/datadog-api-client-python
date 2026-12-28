# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data_attributes import (
        ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes,
    )
    from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data_type import (
        ExperimentsMetricSQLModelPropertyValueV2DTODataType,
    )


class ExperimentsMetricSQLModelPropertyValueV2DTOData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data_attributes import (
            ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes,
        )
        from datadog_api_client.v2.model.experiments_metric_sql_model_property_value_v2_dto_data_type import (
            ExperimentsMetricSQLModelPropertyValueV2DTODataType,
        )

        return {
            "attributes": (ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes,),
            "id": (UUID,),
            "type": (ExperimentsMetricSQLModelPropertyValueV2DTODataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes,
        id: UUID,
        type: ExperimentsMetricSQLModelPropertyValueV2DTODataType,
        **kwargs,
    ):
        """
        JSON:API resource for one known value of a metric SQL model property.

        :param attributes: Fields of a metric SQL model property value.
        :type attributes: ExperimentsMetricSQLModelPropertyValueV2DTODataAttributes

        :param id: ID of the property value.
        :type id: UUID

        :param type: Metric SQL model property values resource type.
        :type type: ExperimentsMetricSQLModelPropertyValueV2DTODataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
