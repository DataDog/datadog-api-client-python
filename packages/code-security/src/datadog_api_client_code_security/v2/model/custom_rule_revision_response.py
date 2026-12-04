# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.custom_rule_revision import CustomRuleRevision


class CustomRuleRevisionResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.custom_rule_revision import CustomRuleRevision

        return {
            "data": (CustomRuleRevision,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: CustomRuleRevision, **kwargs):
        """
        Response containing a single custom rule revision.

        :param data: A specific revision of a custom static analysis rule.
        :type data: CustomRuleRevision
        """
        super().__init__(kwargs)

        self_.data = data
