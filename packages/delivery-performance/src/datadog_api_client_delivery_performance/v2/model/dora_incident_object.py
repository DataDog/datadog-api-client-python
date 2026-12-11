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
    from datadog_api_client_delivery_performance.v2.model.dora_incident_object_attributes import (
        DORAIncidentObjectAttributes,
    )
    from datadog_api_client_delivery_performance.v2.model.dora_failure_type import DORAFailureType


class DORAIncidentObject(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_delivery_performance.v2.model.dora_incident_object_attributes import (
            DORAIncidentObjectAttributes,
        )
        from datadog_api_client_delivery_performance.v2.model.dora_failure_type import DORAFailureType

        return {
            "attributes": (DORAIncidentObjectAttributes,),
            "id": (str,),
            "type": (DORAFailureType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[DORAIncidentObjectAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[DORAFailureType, UnsetType] = unset,
        **kwargs,
    ):
        """
        A DORA incident event.

        :param attributes: The attributes of the incident event.
        :type attributes: DORAIncidentObjectAttributes, optional

        :param id: The ID of the incident event.
        :type id: str, optional

        :param type: JSON:API type for DORA incident events.
        :type type: DORAFailureType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
