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
    from datadog_api_client.v2.model.dem_journey_signal_detail import DemJourneySignalDetail


class DemJourneySignal(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_journey_signal_detail import DemJourneySignalDetail

        return {
            "detail": (DemJourneySignalDetail,),
            "signal_ref": (str,),
            "signal_type": (str,),
            "status": (str,),
        }

    attribute_map = {
        "detail": "detail",
        "signal_ref": "signal_ref",
        "signal_type": "signal_type",
        "status": "status",
    }

    def __init__(
        self_,
        detail: Union[DemJourneySignalDetail, UnsetType] = unset,
        signal_ref: Union[str, UnsetType] = unset,
        signal_type: Union[str, UnsetType] = unset,
        status: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        A technical signal that contributes to the journey's health state. A configured association with the journey doesn't guarantee that a signal appears in this response.

        :param detail: Optional signal-specific details. Only details applicable to the signal type and available in this response are populated.
        :type detail: DemJourneySignalDetail, optional

        :param signal_ref: The ID of the contributing SLO, not the ID of the related test, test suite, or RUM operation.
        :type signal_ref: str, optional

        :param signal_type: The type of the contributing SLO, such as ``test_suite_slo`` or ``operation_slo``.
        :type signal_type: str, optional

        :param status: The evaluated status of this signal, such as ``ok``. An unknown or no-data status doesn't indicate an execution result or a specific cause.
        :type status: str, optional
        """
        if detail is not unset:
            kwargs["detail"] = detail
        if signal_ref is not unset:
            kwargs["signal_ref"] = signal_ref
        if signal_type is not unset:
            kwargs["signal_type"] = signal_type
        if status is not unset:
            kwargs["status"] = status
        super().__init__(kwargs)
