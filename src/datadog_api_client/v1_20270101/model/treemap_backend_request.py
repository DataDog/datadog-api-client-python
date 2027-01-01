# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class TreemapBackendRequest(ModelComposed):
    def __init__(self, **kwargs):
        """
        Treemap Backend Request.

        :param formulas: List of formulas that operate on queries.
        :type formulas: [WidgetFormula], optional

        :param queries: Array of formula queries, used in the formulas request to run multiple queries before operating on their results
        :type queries: [FormulaAndFunctionQueryDefinition]

        :param response_format: Scalar response format discriminator.
        :type response_format: FormulaAndFunctionResponseFormatScalar

        :param sort: Scalar Formula Sort.
        :type sort: ScalarFormulaSort, optional

        :param style: Treemap Request Style.
        :type style: TreemapRequestStyle, optional

        :param q: Process query string (not a metrics query string).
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
        from datadog_api_client.v1_20270101.model.treemap_backend_request_formula import TreemapBackendRequestFormula
        from datadog_api_client.v1_20270101.model.treemap_backend_request_q import TreemapBackendRequestQ

        return {
            "oneOf": [
                TreemapBackendRequestFormula,
                TreemapBackendRequestQ,
            ],
        }
