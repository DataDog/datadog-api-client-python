# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineDatabaseSourceEngineAuthStrategy(ModelSimple):
    """
    The authentication strategy.
        - `sql`: SQL Server authentication, with `User ID` and `Password` in the connection string.
        - `entra_id`: Microsoft Entra ID authentication with `credential`. The connection string must not contain `User ID` or `Password`.

    :param value: Must be one of ["sql", "entra_id"].
    :type value: str
    """

    allowed_values = {
        "sql",
        "entra_id",
    }
    SQL: ClassVar["ObservabilityPipelineDatabaseSourceEngineAuthStrategy"]
    ENTRA_ID: ClassVar["ObservabilityPipelineDatabaseSourceEngineAuthStrategy"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineDatabaseSourceEngineAuthStrategy.SQL = ObservabilityPipelineDatabaseSourceEngineAuthStrategy("sql")
ObservabilityPipelineDatabaseSourceEngineAuthStrategy.ENTRA_ID = ObservabilityPipelineDatabaseSourceEngineAuthStrategy(
    "entra_id"
)
