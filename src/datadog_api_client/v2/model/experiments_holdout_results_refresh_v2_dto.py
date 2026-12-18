# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data import (
        ExperimentsHoldoutResultsRefreshV2DTOData,
    )


class ExperimentsHoldoutResultsRefreshV2DTO(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_holdout_results_refresh_v2_dto_data import (
            ExperimentsHoldoutResultsRefreshV2DTOData,
        )

        return {
            "data": (ExperimentsHoldoutResultsRefreshV2DTOData,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: ExperimentsHoldoutResultsRefreshV2DTOData, **kwargs):
        """
        Acknowledgement that a holdout results refresh was queued.

        :param data: Holdout results refresh resource object.
        :type data: ExperimentsHoldoutResultsRefreshV2DTOData
        """
        super().__init__(kwargs)

        self_.data = data
