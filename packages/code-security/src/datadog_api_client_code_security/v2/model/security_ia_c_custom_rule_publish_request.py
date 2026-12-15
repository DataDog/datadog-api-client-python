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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_publish_data import (
        SecurityIaCCustomRulePublishData,
    )


class SecurityIaCCustomRulePublishRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_publish_data import (
            SecurityIaCCustomRulePublishData,
        )

        return {
            "data": (SecurityIaCCustomRulePublishData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SecurityIaCCustomRulePublishData, **kwargs):
        """
        The request to publish or unpublish an IaC custom rule.

        :param data: The publication state of the IaC custom rule.
        :type data: SecurityIaCCustomRulePublishData
        """
        super().__init__(kwargs)

        self_.data = data
