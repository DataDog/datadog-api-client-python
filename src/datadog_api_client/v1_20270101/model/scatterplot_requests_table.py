# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request import ScatterplotBackendTableRequest
    from datadog_api_client.v1_20270101.model.metric_request import MetricRequest
    from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request_formula import (
        ScatterplotBackendTableRequestFormula,
    )
    from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request_data_projection import (
        ScatterplotBackendTableRequestDataProjection,
    )


class ScatterplotRequestsTable(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request import (
            ScatterplotBackendTableRequest,
        )

        return {
            "table": (ScatterplotBackendTableRequest,),
        }

    attribute_map = {
        "table": "table",
    }

    def __init__(
        self_,
        table: Union[
            ScatterplotBackendTableRequest,
            MetricRequest,
            ScatterplotBackendTableRequestFormula,
            ScatterplotBackendTableRequestDataProjection,
        ],
        **kwargs,
    ):
        """
        Scatterplot Requests Table.

        :param table: Scatterplot Backend Table Request.
        :type table: ScatterplotBackendTableRequest
        """
        super().__init__(kwargs)

        self_.table = table
