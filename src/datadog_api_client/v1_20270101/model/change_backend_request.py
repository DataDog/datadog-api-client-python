# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class ChangeBackendRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Change Backend Request.

        :param change_type: Change Type Options.
        :type change_type: ChangeTypeOptions, optional

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param increase_good: Increase good.
        :type increase_good: bool, optional

        :param limit: Limits the number of rows shown in the Change widget's table UI.
            This is applied after all the change calculations done in the widget code
            unlike any query or request-level limits.
        :type limit: float, optional

        :param order_by: Order By Options.
        :type order_by: OrderByOptions, optional

        :param order_dir: Query Sort Order.
        :type order_dir: QuerySortOrder, optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param show_present: Show present.
        :type show_present: bool, optional

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional

        :param compare_to: Compare To Options.
        :type compare_to: CompareToOptions, optional

        :param q: Query definition. Deprecated - Use `queries` and `formulas` instead.
        :type q: str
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
        from datadog_api_client.v1_20270101.model.change_backend_request_formula import ChangeBackendRequestFormula
        from datadog_api_client.v1_20270101.model.change_backend_request_q import ChangeBackendRequestQ

        return {
            "oneOf": [
                ChangeBackendRequestFormula,
                ChangeBackendRequestQ,
            ],
        }
