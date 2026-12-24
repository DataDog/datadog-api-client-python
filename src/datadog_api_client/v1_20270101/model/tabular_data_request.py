# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class TabularDataRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Requests with responses that can be converted to TableDataFrame

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional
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
        from datadog_api_client.v1_20270101.model.all_list_request_variants import AllListRequestVariants
        from datadog_api_client.v1_20270101.model.scalar_formula_request import ScalarFormulaRequest
        from datadog_api_client.v1_20270101.model.timeseries_formula_request import TimeseriesFormulaRequest
        from datadog_api_client.v1_20270101.model.histogram_request import HistogramRequest

        return {
            "oneOf": [
                AllListRequestVariants,
                ScalarFormulaRequest,
                TimeseriesFormulaRequest,
                HistogramRequest,
            ],
        }
