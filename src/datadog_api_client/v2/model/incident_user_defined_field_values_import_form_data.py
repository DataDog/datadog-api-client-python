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
    @cached_property
    def openapi_types(_):
        return {
            "file": (file_type,),
        }

    attribute_map = {
        "file": "file",
    }

    def __init__(self_, file: Union[file_type, UnsetType] = unset, **kwargs):
        """
        The multipart form used to import valid values into an incident user-defined field from a CSV file.

        :param file: A CSV file with a header row. Each distinct, non-empty value in the selected column becomes a valid value of the field. Required.
        :type file: file_type, optional
        """
        if file is not unset:
            kwargs["file"] = file
        super().__init__(kwargs)
