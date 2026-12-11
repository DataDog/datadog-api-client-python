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
    from datadog_api_client_rum.v2.model.rum_timeseries_columns import RUMTimeseriesColumns


class RUMTimeseriesAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_timeseries_columns import RUMTimeseriesColumns

        return {
            "data": (RUMTimeseriesColumns,),
            "name": (str,),
            "schema": (str,),
        }

    attribute_map = {
        "data": "data",
        "name": "name",
        "schema": "schema",
    }

    def __init__(self_, data: RUMTimeseriesColumns, name: str, schema: str, **kwargs):
        """
        Samples for the requested session timeseries.

        :param data: Aligned timestamp and value columns.
        :type data: RUMTimeseriesColumns

        :param name: Requested timeseries name.
        :type name: str

        :param schema: Stored timeseries schema ( ``object-v2`` ).
        :type schema: str
        """
        super().__init__(kwargs)

        self_.data = data
        self_.name = name
        self_.schema = schema
