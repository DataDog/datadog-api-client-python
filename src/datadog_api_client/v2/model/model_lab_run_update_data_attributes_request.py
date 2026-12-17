# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class ModelLabRunUpdateDataAttributesRequest(ModelNormal):
    validations = {
        "name": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
        }

    attribute_map = {
        "name": "name",
    }

    def __init__(self_, name: str, **kwargs):
        """
        Attributes for updating a Model Lab run.

        :param name: The new name of the run. Leading and trailing whitespace is removed,
            and the result must be between 1 and 256 characters long.
        :type name: str
        """
        super().__init__(kwargs)

        self_.name = name
