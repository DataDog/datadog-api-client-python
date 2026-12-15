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
    from datadog_api_client_error_tracking.v2.model.issue_sample_attributes import IssueSampleAttributes
    from datadog_api_client_error_tracking.v2.model.issue_sample_type import IssueSampleType


class IssueSample(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_sample_attributes import IssueSampleAttributes
        from datadog_api_client_error_tracking.v2.model.issue_sample_type import IssueSampleType

        return {
            "attributes": (IssueSampleAttributes,),
            "id": (str,),
            "type": (IssueSampleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: IssueSampleAttributes, id: str, type: IssueSampleType, **kwargs):
        """
        An error event of the issue, picked because it satisfies one or more sample biases.

        :param attributes: Object containing the information of a sample.
        :type attributes: IssueSampleAttributes

        :param id: Sample identifier.
        :type id: str

        :param type: Type of the object.
        :type type: IssueSampleType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
