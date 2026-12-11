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


class RejectFlagSuggestionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "comment": (str,),
        }

    attribute_map = {
        "comment": "comment",
    }

    def __init__(self_, comment: Union[str, UnsetType] = unset, **kwargs):
        """
        Rejection options for the suggestion.

        :param comment: A comment explaining the rejection.
        :type comment: str, optional
        """
        if comment is not unset:
            kwargs["comment"] = comment
        super().__init__(kwargs)
