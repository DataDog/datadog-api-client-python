# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TopologyMapDataObservabilityLineageQueryDataSource(ModelSimple):
    """
    Data source for the query.

    :param value: If omitted defaults to "data_observability_lineage". Must be one of ["data_observability_lineage"].
    :type value: str
    """

    allowed_values = {
        "data_observability_lineage",
    }
    DATA_OBSERVABILITY_LINEAGE: ClassVar["TopologyMapDataObservabilityLineageQueryDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TopologyMapDataObservabilityLineageQueryDataSource.DATA_OBSERVABILITY_LINEAGE = (
    TopologyMapDataObservabilityLineageQueryDataSource("data_observability_lineage")
)
