# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SignalGroupingStrategyKeyPart(ModelNormal):
    validations = {
        "name": {},
        "source_attributes": {
            "min_items": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "source_attributes": ([str],),
        }

    attribute_map = {
        "name": "name",
        "source_attributes": "source_attributes",
    }

    def __init__(self_, name: str, source_attributes: List[str], **kwargs):
        """
        A value extracted from the triggering security signal for the query template.

        :param name: The variable name used in the strategy query template.
        :type name: str

        :param source_attributes: Security signal attributes checked to resolve the variable.
        :type source_attributes: [str]
        """
        super().__init__(kwargs)

        self_.name = name
        self_.source_attributes = source_attributes
