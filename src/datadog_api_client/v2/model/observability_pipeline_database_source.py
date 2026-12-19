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
    from datadog_api_client.v2.model.observability_pipeline_database_source_engine import (
        ObservabilityPipelineDatabaseSourceEngine,
    )
    from datadog_api_client.v2.model.observability_pipeline_database_source_query import (
        ObservabilityPipelineDatabaseSourceQuery,
    )
    from datadog_api_client.v2.model.observability_pipeline_database_source_type import (
        ObservabilityPipelineDatabaseSourceType,
    )


class ObservabilityPipelineDatabaseSource(ModelNormal):
    validations = {
        "max_connections": {
            "inclusive_maximum": 50,
            "inclusive_minimum": 1,
        },
        "queries": {
            "max_items": 1000,
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_database_source_engine import (
            ObservabilityPipelineDatabaseSourceEngine,
        )
        from datadog_api_client.v2.model.observability_pipeline_database_source_query import (
            ObservabilityPipelineDatabaseSourceQuery,
        )
        from datadog_api_client.v2.model.observability_pipeline_database_source_type import (
            ObservabilityPipelineDatabaseSourceType,
        )

        return {
            "engine": (ObservabilityPipelineDatabaseSourceEngine,),
            "id": (str,),
            "max_connections": (int,),
            "queries": ([ObservabilityPipelineDatabaseSourceQuery],),
            "type": (ObservabilityPipelineDatabaseSourceType,),
        }

    attribute_map = {
        "engine": "engine",
        "id": "id",
        "max_connections": "max_connections",
        "queries": "queries",
        "type": "type",
    }

    def __init__(
        self_,
        engine: ObservabilityPipelineDatabaseSourceEngine,
        id: str,
        queries: List[ObservabilityPipelineDatabaseSourceQuery],
        type: ObservabilityPipelineDatabaseSourceType,
        max_connections: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        The ``database`` source runs SQL queries against a MySQL or Microsoft SQL Server database on a schedule and emits each result row as a log event.
        Queries run in parallel over a connection pool shared by the whole source.

        **Supported pipeline types:** logs

        :param engine: The database to connect to.
        :type engine: ObservabilityPipelineDatabaseSourceEngine

        :param id: The unique identifier for this component. Used in other parts of the pipeline to reference this component (for example, as the ``input`` to downstream components).
        :type id: str

        :param max_connections: Size of the connection pool shared by all queries. Defaults to the number of queries, up to 50. Requires Worker version 2.27 or later.
        :type max_connections: int, optional

        :param queries: The queries to run. Query names must be unique within the source. More than one query requires Worker version 2.27 or later.
        :type queries: [ObservabilityPipelineDatabaseSourceQuery]

        :param type: The source type. Always ``database``.
        :type type: ObservabilityPipelineDatabaseSourceType
        """
        if max_connections is not unset:
            kwargs["max_connections"] = max_connections
        super().__init__(kwargs)

        self_.engine = engine
        self_.id = id
        self_.queries = queries
        self_.type = type
