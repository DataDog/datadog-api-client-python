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
    from datadog_api_client_cloud_security.v2.model.ownership_untagged_findings_data import (
        OwnershipUntaggedFindingsData,
    )


class OwnershipUntaggedFindingsResponse(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_security.v2.model.ownership_untagged_findings_data import (
            OwnershipUntaggedFindingsData,
        )

        return {
            "data": (OwnershipUntaggedFindingsData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: OwnershipUntaggedFindingsData, **kwargs):
        """
        The response returned when counting findings without a team tag by ownership confidence.

        :param data: The data wrapper for an ownership untagged findings response.
        :type data: OwnershipUntaggedFindingsData
        """
        super().__init__(kwargs)

        self_.data = data
