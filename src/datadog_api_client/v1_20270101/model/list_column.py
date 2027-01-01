# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class ListColumn(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "alias": (str,),
            "name": (str,),
        }

    attribute_map = {
        "alias": "alias",
        "name": "name",
    }

    def __init__(self_, name: str, alias: Union[str, UnsetType] = unset, **kwargs):
        """
        Can be used to select specific columns from a result list of data.
        This is the list of fields (or columns) which we are interested in selecting from each row in the list.
        Basically this is the projection from a SELECT.

        :param alias: user-defined alias to use for the column in the output table. This allows more flexible data model by enabling joins between columns with different names
        :type alias: str, optional

        :param name: Name of a column in the source table. For event streams, use the event facet path; for tabular datasets, use the table column name.
        :type name: str
        """
        if alias is not unset:
            kwargs["alias"] = alias
        super().__init__(kwargs)

        self_.name = name
