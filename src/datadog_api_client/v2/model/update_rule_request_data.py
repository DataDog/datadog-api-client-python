# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.rule_attributes_request import RuleAttributesRequest
    from datadog_api_client.v2.model.rule_type import RuleType


class UpdateRuleRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.rule_attributes_request import RuleAttributesRequest
        from datadog_api_client.v2.model.rule_type import RuleType

        return {
            "attributes": (RuleAttributesRequest,),
            "type": (RuleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[RuleAttributesRequest, UnsetType] = unset,
        type: Union[RuleType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for the request to update a scorecard rule.

        :param attributes: Attributes for creating or updating a rule. Server-managed fields (created_at, modified_at, custom) are excluded.
            Set the scorecard with one of ``scorecard_id`` or ``scorecard_name``. When both are sent, ``scorecard_id`` is used.
            For a rule defined in a Git repository ( ``source_repo_id`` or ``source_file_path`` is set), an update ignores the policy and scope fields and changes only the other attributes.
        :type attributes: RuleAttributesRequest, optional

        :param type: The JSON:API type for scorecard rules.
        :type type: RuleType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
