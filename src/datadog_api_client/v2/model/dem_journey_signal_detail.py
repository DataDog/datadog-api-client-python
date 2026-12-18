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
    from datadog_api_client.v2.model.dem_journey_burn_rate_snapshot import DemJourneyBurnRateSnapshot


class DemJourneySignalDetail(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_journey_burn_rate_snapshot import DemJourneyBurnRateSnapshot

        return {
            "burn_rate": (DemJourneyBurnRateSnapshot,),
        }

    attribute_map = {
        "burn_rate": "burn_rate",
    }

    def __init__(self_, burn_rate: Union[DemJourneyBurnRateSnapshot, UnsetType] = unset, **kwargs):
        """
        Optional signal-specific details. Only details applicable to the signal type and available in this response are populated.

        :param burn_rate: The stored SLO burn-rate snapshot, if available. This detail is returned when you get a single journey and can be omitted from search results. An omitted numeric field doesn't mean the value is zero.
        :type burn_rate: DemJourneyBurnRateSnapshot, optional
        """
        if burn_rate is not unset:
            kwargs["burn_rate"] = burn_rate
        super().__init__(kwargs)
