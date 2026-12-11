# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_rum.v2.model.rum_timeseries_attributes import RUMTimeseriesAttributes
    from datadog_api_client_rum.v2.model.rum_timeseries_type import RUMTimeseriesType


class RUMTimeseriesResource(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_timeseries_attributes import RUMTimeseriesAttributes
        from datadog_api_client_rum.v2.model.rum_timeseries_type import RUMTimeseriesType

        return {
            "attributes": (RUMTimeseriesAttributes,),
            "id": (str,),
            "type": (RUMTimeseriesType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: RUMTimeseriesAttributes, id: str, type: RUMTimeseriesType, **kwargs):
        """
        JSON:API resource for the query result.

        :param attributes: Samples for the requested session timeseries.
        :type attributes: RUMTimeseriesAttributes

        :param id: Deterministic identifier for the request parameters.
        :type id: str

        :param type: JSON:API resource type for RUM session timeseries.
        :type type: RUMTimeseriesType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
