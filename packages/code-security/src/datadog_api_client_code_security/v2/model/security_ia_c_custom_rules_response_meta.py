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
    from datadog_api_client_code_security.v2.model.security_ia_c_custom_rules_response_meta_page import (
        SecurityIaCCustomRulesResponseMetaPage,
    )


class SecurityIaCCustomRulesResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_code_security.v2.model.security_ia_c_custom_rules_response_meta_page import (
            SecurityIaCCustomRulesResponseMetaPage,
        )

        return {
            "page": (SecurityIaCCustomRulesResponseMetaPage,),
        }

    attribute_map = {
        "page": "page",
    }

    def __init__(self_, page: SecurityIaCCustomRulesResponseMetaPage, **kwargs):
        """
        Information about the list of rules.

        :param page: Pagination information.
        :type page: SecurityIaCCustomRulesResponseMetaPage
        """
        super().__init__(kwargs)

        self_.page = page
