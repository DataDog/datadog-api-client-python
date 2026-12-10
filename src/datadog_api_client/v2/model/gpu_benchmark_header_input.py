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


class GpuBenchmarkHeaderInput(ModelNormal):
    validations = {
        "name": {
            "max_length": 256,
        },
        "value": {
            "max_length": 8192,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "value": (str,),
        }

    attribute_map = {
        "name": "name",
        "value": "value",
    }

    def __init__(self_, name: str, value: Union[str, UnsetType] = unset, **kwargs):
        """
        A custom header to send with every request, for example an API token. On create, every header needs a value. On update, a header without a value keeps the value stored for that name. Not supported when the location type is ``cluster``.

        :param name: The header name: an HTTP token, unique case-insensitively. Headers set by the load generator, and names starting with ``proxy-`` , are rejected.
        :type name: str

        :param value: The header value. Write-only: it is stored encrypted and never returned.
        :type value: str, optional
        """
        if value is not unset:
            kwargs["value"] = value
        super().__init__(kwargs)

        self_.name = name
