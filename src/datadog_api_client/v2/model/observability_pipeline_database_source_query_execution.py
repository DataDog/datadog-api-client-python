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
    from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution_mode import (
        ObservabilityPipelineDatabaseSourceQueryExecutionMode,
    )


class ObservabilityPipelineDatabaseSourceQueryExecution(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution_mode import (
            ObservabilityPipelineDatabaseSourceQueryExecutionMode,
        )

        return {
            "column": (str,),
            "mode": (ObservabilityPipelineDatabaseSourceQueryExecutionMode,),
            "start_value": (str,),
        }

    attribute_map = {
        "column": "column",
        "mode": "mode",
        "start_value": "start_value",
    }

    def __init__(
        self_,
        mode: ObservabilityPipelineDatabaseSourceQueryExecutionMode,
        column: Union[str, UnsetType] = unset,
        start_value: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        How the query runs and where it resumes between executions.

        :param column: Column used to track new rows, such as an auto-incrementing ID or a timestamp. Required when ``mode`` is ``incremental``.
            Sort rows by this column in the direction of the comparison: ``>`` or ``>=`` with ``ORDER BY <column>`` , ``<`` or ``<=`` with ``ORDER BY <column> DESC``.
        :type column: str, optional

        :param mode: The execution mode.

            * ``batch`` : Runs the same query on each execution and returns all results. Ignores end-to-end acknowledgments.
            * ``incremental`` : Runs a parameterized query that returns only rows past a stored checkpoint. The query must include a placeholder for the checkpoint value ( ``?`` for MySQL, ``@P1`` for Microsoft SQL Server) and an ``ORDER BY`` clause on ``column``.
        :type mode: ObservabilityPipelineDatabaseSourceQueryExecutionMode

        :param start_value: Checkpoint value to start querying from when no checkpoint is stored. Required when ``mode`` is ``incremental``. Changing ``start_value`` or ``column`` discards the stored checkpoint.
        :type start_value: str, optional
        """
        if column is not unset:
            kwargs["column"] = column
        if start_value is not unset:
            kwargs["start_value"] = start_value
        super().__init__(kwargs)

        self_.mode = mode
