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
    from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth import (
        ObservabilityPipelineDatabaseSourceEngineAuth,
    )
    from datadog_api_client.v2.model.observability_pipeline_database_source_engine_type import (
        ObservabilityPipelineDatabaseSourceEngineType,
    )


class ObservabilityPipelineDatabaseSourceEngine(ModelNormal):
    validations = {
        "connection_string_key": {},
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_database_source_engine_auth import (
            ObservabilityPipelineDatabaseSourceEngineAuth,
        )
        from datadog_api_client.v2.model.observability_pipeline_database_source_engine_type import (
            ObservabilityPipelineDatabaseSourceEngineType,
        )

        return {
            "auth": (ObservabilityPipelineDatabaseSourceEngineAuth,),
            "connection_string_key": (str,),
            "type": (ObservabilityPipelineDatabaseSourceEngineType,),
        }

    attribute_map = {
        "auth": "auth",
        "connection_string_key": "connection_string_key",
        "type": "type",
    }

    def __init__(
        self_,
        type: ObservabilityPipelineDatabaseSourceEngineType,
        auth: Union[ObservabilityPipelineDatabaseSourceEngineAuth, UnsetType] = unset,
        connection_string_key: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        The database to connect to.

        :param auth: How the source authenticates to Microsoft SQL Server. Required when ``type`` is ``mssql`` , and not allowed for other engines.
        :type auth: ObservabilityPipelineDatabaseSourceEngineAuth, optional

        :param connection_string_key: Name of the environment variable or secret that holds the database connection string. For ``mssql`` , use an ADO.NET connection string. Defaults to ``SOURCE_DATABASE_CONNECTION_STRING``.
        :type connection_string_key: str, optional

        :param type: The database engine. ``mssql`` covers Microsoft SQL Server, Azure SQL Database, and Azure SQL Managed Instance, and requires Worker version 2.27 or later.
        :type type: ObservabilityPipelineDatabaseSourceEngineType
        """
        if auth is not unset:
            kwargs["auth"] = auth
        if connection_string_key is not unset:
            kwargs["connection_string_key"] = connection_string_key
        super().__init__(kwargs)

        self_.type = type
