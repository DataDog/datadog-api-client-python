# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.scatter_plot_dimension import ScatterPlotDimension
    from datadog_api_client.v1_20270101.model.widget_formula_limit import WidgetFormulaLimit
    from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
    from datadog_api_client.v1_20270101.model.widget_formula_style import WidgetFormulaStyle


class ScatterplotFormula(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.scatter_plot_dimension import ScatterPlotDimension
        from datadog_api_client.v1_20270101.model.widget_formula_limit import WidgetFormulaLimit
        from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
        from datadog_api_client.v1_20270101.model.widget_formula_style import WidgetFormulaStyle

        return {
            "alias": (str,),
            "dimension": (ScatterPlotDimension,),
            "formula": (str,),
            "limit": (WidgetFormulaLimit,),
            "number_format": (WidgetNumberFormat,),
            "style": (WidgetFormulaStyle,),
        }

    attribute_map = {
        "alias": "alias",
        "dimension": "dimension",
        "formula": "formula",
        "limit": "limit",
        "number_format": "number_format",
        "style": "style",
    }

    def __init__(
        self_,
        dimension: ScatterPlotDimension,
        formula: str,
        alias: Union[str, UnsetType] = unset,
        limit: Union[WidgetFormulaLimit, UnsetType] = unset,
        number_format: Union[WidgetNumberFormat, UnsetType] = unset,
        style: Union[WidgetFormulaStyle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Scatterplot Formula.

        :param alias: Optional human-readable display alias.
        :type alias: str, optional

        :param dimension: Scatter Plot Dimension.
        :type dimension: ScatterPlotDimension

        :param formula: String expression built from queries, formulas, and functions.
        :type formula: str

        :param limit: Options for limiting results returned.
        :type limit: WidgetFormulaLimit, optional

        :param number_format: Widget Number Format.
        :type number_format: WidgetNumberFormat, optional

        :param style: Widget Formula Style.
        :type style: WidgetFormulaStyle, optional
        """
        if alias is not unset:
            kwargs["alias"] = alias
        if limit is not unset:
            kwargs["limit"] = limit
        if number_format is not unset:
            kwargs["number_format"] = number_format
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.dimension = dimension
        self_.formula = formula
