# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class IndexedListStreamDataSource(ModelSimple):
    """
    Data source for indexed list stream queries.

    :param value: Must be one of ["errors_stream", "recommendations_stream", "security_runtime_stream", "database_recommendations_stream"].
    :type value: str
    """

    allowed_values = {
        "errors_stream",
        "recommendations_stream",
        "security_runtime_stream",
        "database_recommendations_stream",
    }
    ERRORS_STREAM: ClassVar["IndexedListStreamDataSource"]
    RECOMMENDATIONS_STREAM: ClassVar["IndexedListStreamDataSource"]
    SECURITY_RUNTIME_STREAM: ClassVar["IndexedListStreamDataSource"]
    DATABASE_RECOMMENDATIONS_STREAM: ClassVar["IndexedListStreamDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


IndexedListStreamDataSource.ERRORS_STREAM = IndexedListStreamDataSource("errors_stream")
IndexedListStreamDataSource.RECOMMENDATIONS_STREAM = IndexedListStreamDataSource("recommendations_stream")
IndexedListStreamDataSource.SECURITY_RUNTIME_STREAM = IndexedListStreamDataSource("security_runtime_stream")
IndexedListStreamDataSource.DATABASE_RECOMMENDATIONS_STREAM = IndexedListStreamDataSource(
    "database_recommendations_stream"
)
