# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SignalGroupingStrategySpecKeyPart(ModelNormal):
    validations = {
        "name": {},
        "source_attributes": {
            "max_items": 5,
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
        A value extracted from security signals to group them.

        :param name: The key part name used in ``condition``. Use up to 32 letters, digits, and underscores, starting with a letter or an underscore. Names are case-insensitive and cannot be ``and`` , ``or`` , or ``not``.
        :type name: str

        :param source_attributes: Security signal attributes checked, in order, to resolve the value. Each one is an attribute path you can query, such as ``@usr.id`` or ``host``.
        :type source_attributes: [str]
        """
        super().__init__(kwargs)

        self_.name = name
        self_.source_attributes = source_attributes
