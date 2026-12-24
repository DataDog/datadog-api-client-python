# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v1_20270101.model.table_formula_formula_cell_display_mode import (
        TableFormulaFormulaCellDisplayMode,
    )
    from datadog_api_client.v1_20270101.model.conditional_formats import ConditionalFormats
    from datadog_api_client.v1_20270101.model.widget_formula_limit import WidgetFormulaLimit
    from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
    from datadog_api_client.v1_20270101.model.widget_formula_style import WidgetFormulaStyle
    from datadog_api_client.v1_20270101.model.threshold_formatting_rule import ThresholdFormattingRule
    from datadog_api_client.v1_20270101.model.range_formatting_rule import RangeFormattingRule


class TableFormulaFormula(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.table_formula_formula_cell_display_mode import (
            TableFormulaFormulaCellDisplayMode,
        )
        from datadog_api_client.v1_20270101.model.conditional_formats import ConditionalFormats
        from datadog_api_client.v1_20270101.model.widget_formula_limit import WidgetFormulaLimit
        from datadog_api_client.v1_20270101.model.widget_number_format import WidgetNumberFormat
        from datadog_api_client.v1_20270101.model.widget_formula_style import WidgetFormulaStyle

        return {
            "alias": (str,),
            "cell_display_mode": (TableFormulaFormulaCellDisplayMode,),
            "cell_display_mode_options": (dict,),
            "conditional_formats": (ConditionalFormats,),
            "formula": (str,),
            "limit": (WidgetFormulaLimit,),
            "number_format": (WidgetNumberFormat,),
            "style": (WidgetFormulaStyle,),
        }

    attribute_map = {
        "alias": "alias",
        "cell_display_mode": "cell_display_mode",
        "cell_display_mode_options": "cell_display_mode_options",
        "conditional_formats": "conditional_formats",
        "formula": "formula",
        "limit": "limit",
        "number_format": "number_format",
        "style": "style",
    }

    def __init__(
        self_,
        formula: str,
        alias: Union[str, UnsetType] = unset,
        cell_display_mode: Union[TableFormulaFormulaCellDisplayMode, UnsetType] = unset,
        cell_display_mode_options: Union[dict, UnsetType] = unset,
        conditional_formats: Union[
            ConditionalFormats, List[ThresholdFormattingRule], List[RangeFormattingRule], UnsetType
        ] = unset,
        limit: Union[WidgetFormulaLimit, UnsetType] = unset,
        number_format: Union[WidgetNumberFormat, UnsetType] = unset,
        style: Union[WidgetFormulaStyle, UnsetType] = unset,
        **kwargs,
    ):
        """
        Table Formula Formula.

        :param alias: Optional human-readable display alias.
        :type alias: str, optional

        :param cell_display_mode: Table Formula Formula Cell Display Mode.
        :type cell_display_mode: TableFormulaFormulaCellDisplayMode, optional

        :param cell_display_mode_options: Cell display mode options.
        :type cell_display_mode_options: dict, optional

        :param conditional_formats: Conditional formatting rules: either a list of threshold rules or a single range formatting rule.
        :type conditional_formats: ConditionalFormats, optional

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
        if cell_display_mode is not unset:
            kwargs["cell_display_mode"] = cell_display_mode
        if cell_display_mode_options is not unset:
            kwargs["cell_display_mode_options"] = cell_display_mode_options
        if conditional_formats is not unset:
            kwargs["conditional_formats"] = conditional_formats
        if limit is not unset:
            kwargs["limit"] = limit
        if number_format is not unset:
            kwargs["number_format"] = number_format
        if style is not unset:
            kwargs["style"] = style
        super().__init__(kwargs)

        self_.formula = formula
