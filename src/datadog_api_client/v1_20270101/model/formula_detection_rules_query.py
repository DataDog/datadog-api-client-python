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
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_compute import (
        FormulaAndFunctionEventQueryDefinitionCompute,
    )
    from datadog_api_client.v1_20270101.model.formula_detection_rules_query_data_source import (
        FormulaDetectionRulesQueryDataSource,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by_config import (
        FormulaAndFunctionEventQueryGroupByConfig,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
        FormulaAndFunctionEventQueryDefinitionSearch,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by import (
        FormulaAndFunctionEventQueryGroupBy,
    )
    from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by_fields import (
        FormulaAndFunctionEventQueryGroupByFields,
    )


class FormulaDetectionRulesQuery(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_compute import (
            FormulaAndFunctionEventQueryDefinitionCompute,
        )
        from datadog_api_client.v1_20270101.model.formula_detection_rules_query_data_source import (
            FormulaDetectionRulesQueryDataSource,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_group_by_config import (
            FormulaAndFunctionEventQueryGroupByConfig,
        )
        from datadog_api_client.v1_20270101.model.formula_and_function_event_query_definition_search import (
            FormulaAndFunctionEventQueryDefinitionSearch,
        )

        return {
            "compute": (FormulaAndFunctionEventQueryDefinitionCompute,),
            "data_source": (FormulaDetectionRulesQueryDataSource,),
            "group_by": (FormulaAndFunctionEventQueryGroupByConfig,),
            "name": (str,),
            "search": (FormulaAndFunctionEventQueryDefinitionSearch,),
        }

    attribute_map = {
        "compute": "compute",
        "data_source": "data_source",
        "group_by": "group_by",
        "name": "name",
        "search": "search",
    }

    def __init__(
        self_,
        compute: FormulaAndFunctionEventQueryDefinitionCompute,
        data_source: FormulaDetectionRulesQueryDataSource,
        name: str,
        search: FormulaAndFunctionEventQueryDefinitionSearch,
        group_by: Union[
            FormulaAndFunctionEventQueryGroupByConfig,
            List[FormulaAndFunctionEventQueryGroupBy],
            FormulaAndFunctionEventQueryGroupByFields,
            UnsetType,
        ] = unset,
        **kwargs,
    ):
        """
        Formula Detection Rules Query.

        :param compute: Formula And Function Event Query Definition Compute.
        :type compute: FormulaAndFunctionEventQueryDefinitionCompute

        :param data_source: Data source for the query.
        :type data_source: FormulaDetectionRulesQueryDataSource

        :param group_by: Formula And Function Event Query Group By Config.
        :type group_by: FormulaAndFunctionEventQueryGroupByConfig, optional

        :param name: the variable name that will be used in a formula
        :type name: str

        :param search: Search query configuration for events-platform queries.
        :type search: FormulaAndFunctionEventQueryDefinitionSearch
        """
        if group_by is not unset:
            kwargs["group_by"] = group_by
        super().__init__(kwargs)

        self_.compute = compute
        self_.data_source = data_source
        self_.name = name
        self_.search = search
