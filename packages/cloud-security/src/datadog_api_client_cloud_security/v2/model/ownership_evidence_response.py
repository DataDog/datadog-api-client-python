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
    from datadog_api_client_cloud_security.v2.model.ownership_evidence_data import OwnershipEvidenceData


class OwnershipEvidenceResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.ownership_evidence_data import OwnershipEvidenceData

        return {
            "data": (OwnershipEvidenceData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OwnershipEvidenceData, **kwargs):
        """
        The response returned when retrieving the evidence backing an ownership inference for an owner type.

        :param data: The data wrapper for an ownership evidence response.
        :type data: OwnershipEvidenceData
        """
        super().__init__(kwargs)

        self_.data = data
