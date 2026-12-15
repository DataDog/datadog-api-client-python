# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_metrics.v2.model.metric_ingested_indexed_volume_type import MetricIngestedIndexedVolumeType


class MetricVolumesRelationshipData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_metrics.v2.model.metric_ingested_indexed_volume_type import (
            MetricIngestedIndexedVolumeType,
        )

        return {
            "id": (str,),
            "type": (MetricIngestedIndexedVolumeType,),
        }

    attribute_map = {
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: Union[str, UnsetType] = unset,
        type: Union[MetricIngestedIndexedVolumeType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Relationship data for a metric volume.

        :param id: The metric name for this resource.
        :type id: str, optional

        :param type: The metric ingested and indexed volume type.
        :type type: MetricIngestedIndexedVolumeType, optional
        """
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
