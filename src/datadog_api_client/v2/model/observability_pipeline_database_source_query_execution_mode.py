# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineDatabaseSourceQueryExecutionMode(ModelSimple):
    """
    The execution mode.
        - `batch`: Runs the same query on each execution and returns all results. Ignores end-to-end acknowledgments.
        - `incremental`: Runs a parameterized query that returns only rows past a stored checkpoint. The query must include a placeholder for the checkpoint value (`?` for MySQL, `@P1` for Microsoft SQL Server) and an `ORDER BY` clause on `column`.

    :param value: Must be one of ["batch", "incremental"].
    :type value: str
    """

    allowed_values = {
        "batch",
        "incremental",
    }
    BATCH: ClassVar["ObservabilityPipelineDatabaseSourceQueryExecutionMode"]
    INCREMENTAL: ClassVar["ObservabilityPipelineDatabaseSourceQueryExecutionMode"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineDatabaseSourceQueryExecutionMode.BATCH = ObservabilityPipelineDatabaseSourceQueryExecutionMode(
    "batch"
)
ObservabilityPipelineDatabaseSourceQueryExecutionMode.INCREMENTAL = (
    ObservabilityPipelineDatabaseSourceQueryExecutionMode("incremental")
)
