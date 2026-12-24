# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class LogsPatternsQueryStatus(ModelSimple):
    """
    Execution status of the query. While it is `running`, poll the query to get more
        complete results.

    :param value: Must be one of ["running", "done", "cancelled"].
    :type value: str
    """

    allowed_values = {
        "running",
        "done",
        "cancelled",
    }
    RUNNING: ClassVar["LogsPatternsQueryStatus"]
    DONE: ClassVar["LogsPatternsQueryStatus"]
    CANCELLED: ClassVar["LogsPatternsQueryStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


LogsPatternsQueryStatus.RUNNING = LogsPatternsQueryStatus("running")
LogsPatternsQueryStatus.DONE = LogsPatternsQueryStatus("done")
LogsPatternsQueryStatus.CANCELLED = LogsPatternsQueryStatus("cancelled")
