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
    from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes import (
        IssuesSearchRequestDataAttributes,
    )
    from datadog_api_client_error_tracking.v2.model.issues_search_request_data_type import IssuesSearchRequestDataType


class IssuesSearchRequestData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issues_search_request_data_attributes import (
            IssuesSearchRequestDataAttributes,
        )
        from datadog_api_client_error_tracking.v2.model.issues_search_request_data_type import (
            IssuesSearchRequestDataType,
        )

        return {
            "attributes": (IssuesSearchRequestDataAttributes,),
            "type": (IssuesSearchRequestDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: IssuesSearchRequestDataAttributes, type: IssuesSearchRequestDataType, **kwargs):
        """
        Search issues request.

        :param attributes: Object describing a search issue request.
        :type attributes: IssuesSearchRequestDataAttributes

        :param type: Type of the object.
        :type type: IssuesSearchRequestDataType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
