# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class TagRuleInclude(ModelSimple):
    """
    A related resource to include alongside a tag rule in the response. Currently the only supported value is `score`.

    :param value: If omitted defaults to "score". Must be one of ["score"].
    :type value: str
    """

    allowed_values = {
        "score",
    }
    SCORE: ClassVar["TagRuleInclude"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


TagRuleInclude.SCORE = TagRuleInclude("score")
