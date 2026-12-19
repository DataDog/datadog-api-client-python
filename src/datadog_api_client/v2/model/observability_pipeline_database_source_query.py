# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution import (
        ObservabilityPipelineDatabaseSourceQueryExecution,
    )


class ObservabilityPipelineDatabaseSourceQuery(ModelNormal):
    validations = {
        "file_path": {
            "max_length": 4095,
        },
        "name": {
            "max_length": 64,
        },
        "schedule": {},
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.observability_pipeline_database_source_query_execution import (
            ObservabilityPipelineDatabaseSourceQueryExecution,
        )

        return {
            "execution": (ObservabilityPipelineDatabaseSourceQueryExecution,),
            "file_path": (str,),
            "name": (str,),
            "schedule": (str,),
        }

    attribute_map = {
        "execution": "execution",
        "file_path": "file_path",
        "name": "name",
        "schedule": "schedule",
    }

    def __init__(
        self_,
        execution: ObservabilityPipelineDatabaseSourceQueryExecution,
        file_path: str,
        name: str,
        schedule: str,
        **kwargs,
    ):
        """
        A SQL query that the source runs on a schedule.

        :param execution: How the query runs and where it resumes between executions.
        :type execution: ObservabilityPipelineDatabaseSourceQueryExecution

        :param file_path: Relative path to the ``.sql`` file that holds the query, resolved under the Worker's configuration directory.
        :type file_path: str

        :param name: The name of the query. Only alphanumeric characters, underscores, and hyphens are allowed.
        :type name: str

        :param schedule: A 5-field cron expression (minute hour day month weekday), in UTC, for when to run the query.
        :type schedule: str
        """
        super().__init__(kwargs)

        self_.execution = execution
        self_.file_path = file_path
        self_.name = name
        self_.schedule = schedule
