# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class RelationalDataQueryDataSource(ModelSimple):
    """
    Table source type to query: `reference_table` for customer-managed reference tables, or `managed_resource` for Datadog-managed resource tables.

    :param value: Must be one of ["reference_table", "managed_resource"].
    :type value: str
    """

    allowed_values = {
        "reference_table",
        "managed_resource",
    }
    REFERENCE_TABLE: ClassVar["RelationalDataQueryDataSource"]
    MANAGED_RESOURCE: ClassVar["RelationalDataQueryDataSource"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


RelationalDataQueryDataSource.REFERENCE_TABLE = RelationalDataQueryDataSource("reference_table")
RelationalDataQueryDataSource.MANAGED_RESOURCE = RelationalDataQueryDataSource("managed_resource")
