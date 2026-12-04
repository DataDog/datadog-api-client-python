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
    from datadog_api_client_bits_ai.v2.model.list_investigations_response_data_attributes import (
        ListInvestigationsResponseDataAttributes,
    )
    from datadog_api_client_bits_ai.v2.model.investigation_type import InvestigationType


class ListInvestigationsResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_bits_ai.v2.model.list_investigations_response_data_attributes import (
            ListInvestigationsResponseDataAttributes,
        )
        from datadog_api_client_bits_ai.v2.model.investigation_type import InvestigationType

        return {
            "attributes": (ListInvestigationsResponseDataAttributes,),
            "id": (str,),
            "type": (InvestigationType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_, attributes: ListInvestigationsResponseDataAttributes, id: str, type: InvestigationType, **kwargs
    ):
        """
        Data for an investigation list item.

        :param attributes: Attributes of an investigation list item.
        :type attributes: ListInvestigationsResponseDataAttributes

        :param id: The unique identifier of the investigation.
        :type id: str

        :param type: The resource type for investigations.
        :type type: InvestigationType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
