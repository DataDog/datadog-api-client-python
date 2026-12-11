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
    from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes


class CaseUpdateAttributesAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_case_management.v2.model.case_object_attributes import CaseObjectAttributes

        return {
            "attributes": (CaseObjectAttributes,),
        }

    attribute_map = {
        "attributes": "attributes",
    }

    def __init__(self_, attributes: CaseObjectAttributes, **kwargs):
        """
        Work item update attributes.

        :param attributes: Key-value pairs of work item attributes. Each key maps to an array of string values, used for flexible metadata such as labels or tags.
        :type attributes: CaseObjectAttributes
        """
        super().__init__(kwargs)

        self_.attributes = attributes
