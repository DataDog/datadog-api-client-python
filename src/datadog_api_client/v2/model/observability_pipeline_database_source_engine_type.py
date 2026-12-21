# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ObservabilityPipelineDatabaseSourceEngineType(ModelSimple):
    """
    The database engine. `mssql` covers Microsoft SQL Server, Azure SQL Database, and Azure SQL Managed Instance, and requires Worker version 2.27 or later.

    :param value: Must be one of ["mysql", "mssql"].
    :type value: str
    """

    allowed_values = {
        "mysql",
        "mssql",
    }
    MYSQL: ClassVar["ObservabilityPipelineDatabaseSourceEngineType"]
    MSSQL: ClassVar["ObservabilityPipelineDatabaseSourceEngineType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ObservabilityPipelineDatabaseSourceEngineType.MYSQL = ObservabilityPipelineDatabaseSourceEngineType("mysql")
ObservabilityPipelineDatabaseSourceEngineType.MSSQL = ObservabilityPipelineDatabaseSourceEngineType("mssql")
