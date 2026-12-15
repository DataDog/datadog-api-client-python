# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output_attribute import (
        ApplicationSecurityWafCustomRuleOutputAttribute,
    )


class ApplicationSecurityWafCustomRuleOutput(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_app_api_protection.v2.model.application_security_waf_custom_rule_output_attribute import (
            ApplicationSecurityWafCustomRuleOutputAttribute,
        )

        return {
            "attributes": ([ApplicationSecurityWafCustomRuleOutputAttribute],),
            "event": (bool,),
            "keep": (bool,),
        }

    attribute_map = {
        "attributes": "attributes",
        "event": "event",
        "keep": "keep",
    }

    def __init__(
        self_,
        attributes: Union[List[ApplicationSecurityWafCustomRuleOutputAttribute], UnsetType] = unset,
        event: Union[bool, UnsetType] = unset,
        keep: Union[bool, UnsetType] = unset,
        **kwargs,
    ):
        """
        What the WAF custom rule produces when it matches, instead of an action. Cannot be combined with ``action``.

        :param attributes: Attributes added to the trace.
        :type attributes: [ApplicationSecurityWafCustomRuleOutputAttribute], optional

        :param event: Indicates whether a security event is generated. Defaults to ``true``.
        :type event: bool, optional

        :param keep: Indicates whether the trace is kept. Defaults to ``true``.
        :type keep: bool, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if event is not unset:
            kwargs["event"] = event
        if keep is not unset:
            kwargs["keep"] = keep
        super().__init__(kwargs)
