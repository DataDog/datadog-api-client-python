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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_attributes import (
        SecurityIaCCustomRuleRevisionAttributes,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_type import (
        SecurityIaCCustomRuleRevisionType,
    )


class SecurityIaCCustomRuleRevisionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_attributes import (
            SecurityIaCCustomRuleRevisionAttributes,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_type import (
            SecurityIaCCustomRuleRevisionType,
        )

        return {
            "attributes": (SecurityIaCCustomRuleRevisionAttributes,),
            "id": (str,),
            "type": (SecurityIaCCustomRuleRevisionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: SecurityIaCCustomRuleRevisionAttributes,
        id: str,
        type: SecurityIaCCustomRuleRevisionType,
        **kwargs,
    ):
        """
        One revision of an IaC custom rule.

        :param attributes: The attributes of one revision of an IaC custom rule.
        :type attributes: SecurityIaCCustomRuleRevisionAttributes

        :param id: The ID of the revision.
        :type id: str

        :param type: The type of the resource. The value is always ``iac_custom_rule_revisions``.
        :type type: SecurityIaCCustomRuleRevisionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
