# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ScatterplotBackendTableRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Scatterplot Backend Table Request.

        :param q: Widget query. Deprecated - Use `queries` and `formulas` instead.
        :type q: str

        :param formulas: List of formulas that operate on queries.
        :type formulas: [ScatterplotFormula]

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional

        :param limit: Limit.
        :type limit: float, optional

        :param projection: Determines the mapping of dataset dimensions to a scatterplot dimension.

            For example:
             type: 'scatterplot',
             dimensions: [
                 {column: 'service', dimension: 'group'},
                 {column: 'rows_count', dimension: 'x'},
                 {column: 'queryDuration', dimension: 'y'},
             ]
        :type projection: ScatterplotProjection

        :param query: Non-aggregated query over events platform data, matching data points directly
        :type query: EventsPlatformDataProjectionQuery

        :param request_type: Data projection request type discriminator.
        :type request_type: DataProjectionRequestType
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v1_20270101.model.metric_request import MetricRequest
        from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request_formula import (
            ScatterplotBackendTableRequestFormula,
        )
        from datadog_api_client.v1_20270101.model.scatterplot_backend_table_request_data_projection import (
            ScatterplotBackendTableRequestDataProjection,
        )

        return {
            "oneOf": [
                MetricRequest,
                ScatterplotBackendTableRequestFormula,
                ScatterplotBackendTableRequestDataProjection,
            ],
        }
