# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    file_type,
    unset,
    UnsetType,
)


class IncidentUserDefinedFieldValuesImportFormData(ModelNormal):
    validations = {
        "column_name": {
            "max_length": 255,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "column_idx": (int,),
            "column_name": (str,),
            "file": (file_type,),
            "replace_values": (bool,),
        }

    attribute_map = {
        "column_idx": "column_idx",
        "column_name": "column_name",
        "file": "file",
        "replace_values": "replace_values",
    }

    def __init__(
        self_,
        file: file_type,
        column_idx: Union[int, UnsetType] = unset,
        column_name: Union[str, UnsetType] = unset,
        replace_values: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        The multipart form used to import valid values into an incident user-defined field from a CSV file. At least one of ``column_name`` and ``column_idx`` is required. If neither is provided, the request returns HTTP 400 Bad Request.

        :param column_idx: The zero-based index of the column to read values from. Takes precedence over ``column_name``.
        :type column_idx: int, optional

        :param column_name: The header of the column to read values from. Matching is case-insensitive and ignores surrounding whitespace.
        :type column_name: str, optional

        :param file: A CSV file with a header row. Each distinct, non-empty value in the selected column becomes a valid value of the field.
        :type file: file_type

        :param replace_values: Whether to replace the field's existing valid values with the imported ones. When ``false`` , imported values are appended to the existing ones.
        :type replace_values: bool, optional
        """
        if column_idx is not unset:
            kwargs["column_idx"] = column_idx
        if column_name is not unset:
            kwargs["column_name"] = column_name
        if replace_values is not unset:
            kwargs["replace_values"] = replace_values
        super().__init__(kwargs)

        self_.file = file
