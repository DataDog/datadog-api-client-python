# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_data import (
        SecurityIaCCustomRuleRevisionData,
    )
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revisions_response_meta import (
        SecurityIaCCustomRuleRevisionsResponseMeta,
    )


class SecurityIaCCustomRuleRevisionsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revision_data import (
            SecurityIaCCustomRuleRevisionData,
        )
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rule_revisions_response_meta import (
            SecurityIaCCustomRuleRevisionsResponseMeta,
        )

        return {
            "data": ([SecurityIaCCustomRuleRevisionData],),
            "meta": (SecurityIaCCustomRuleRevisionsResponseMeta,),
        }

    attribute_map = {
        "data": "data",
        "meta": "meta",
    }

    def __init__(
        self_, data: List[SecurityIaCCustomRuleRevisionData], meta: SecurityIaCCustomRuleRevisionsResponseMeta, **kwargs
    ):
        """
        A page of revisions of an IaC custom rule.

        :param data: A list of revisions of an IaC custom rule, newest first.
        :type data: [SecurityIaCCustomRuleRevisionData]

        :param meta: Information about the list of revisions.
        :type meta: SecurityIaCCustomRuleRevisionsResponseMeta
        """
        super().__init__(kwargs)

        self_.data = data
        self_.meta = meta
