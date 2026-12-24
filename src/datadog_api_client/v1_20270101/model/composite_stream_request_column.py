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
    from datadog_api_client.v1_20270101.model.list_stream_column_width import ListStreamColumnWidth


class CompositeStreamRequestColumn(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.list_stream_column_width import ListStreamColumnWidth

        return {
            "alias": (str,),
            "field": (str,),
            "source": (str,),
            "width": (ListStreamColumnWidth,),
        }

    attribute_map = {
        "alias": "alias",
        "field": "field",
        "source": "source",
        "width": "width",
    }

    def __init__(
        self_,
        field: str,
        width: Union[ListStreamColumnWidth, float, str],
        alias: Union[str, UnsetType] = unset,
        source: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Composite Stream Request Column.

        :param alias: Optional human-readable display alias.
        :type alias: str, optional

        :param field: Field.
        :type field: str

        :param source: Source.
        :type source: str, optional

        :param width: Column width configuration for list stream widgets.
        :type width: ListStreamColumnWidth
        """
        if alias is not unset:
            kwargs["alias"] = alias
        if source is not unset:
            kwargs["source"] = source
        super().__init__(kwargs)

        self_.field = field
        self_.width = width
