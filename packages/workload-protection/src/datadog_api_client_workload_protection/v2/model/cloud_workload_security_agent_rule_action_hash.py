# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CloudWorkloadSecurityAgentRuleActionHash(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "field": (str,),
            "max_file_size": (int,),
        }

    attribute_map = {
        "field": "field",
        "max_file_size": "max_file_size",
    }

    def __init__(self_, field: Union[str, UnsetType] = unset, max_file_size: Union[int, UnsetType] = unset, **kwargs):
        """
        Hash file specified by the field attribute

        :param field: The field of the hash action
        :type field: str, optional

        :param max_file_size: The maximum size of the files to hash, in bytes.
        :type max_file_size: int, optional
        """
        if field is not unset:
            kwargs["field"] = field
        if max_file_size is not unset:
            kwargs["max_file_size"] = max_file_size
        super().__init__(kwargs)
