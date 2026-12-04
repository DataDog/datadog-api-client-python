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


class StatuspageAccountUpdateAttributes(ModelNormal):
    validations = {
        "api_key": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "api_key": (str,),
        }

    attribute_map = {
        "api_key": "api_key",
    }

    def __init__(self_, api_key: Union[str, UnsetType] = unset, **kwargs):
        """
        The Statuspage account attributes for an update request.

        :param api_key: The Statuspage API key for your Statuspage account.
        :type api_key: str, optional
        """
        if api_key is not unset:
            kwargs["api_key"] = api_key
        super().__init__(kwargs)
