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
    from datadog_api_client.v2.model.outcome_included_entity_attributes import OutcomeIncludedEntityAttributes
    from datadog_api_client.v2.model.entity_response_data_type import EntityResponseDataType


class OutcomeIncludedEntity(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcome_included_entity_attributes import OutcomeIncludedEntityAttributes
        from datadog_api_client.v2.model.entity_response_data_type import EntityResponseDataType

        return {
            "attributes": (OutcomeIncludedEntityAttributes,),
            "id": (str,),
            "type": (EntityResponseDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: str,
        type: EntityResponseDataType,
        attributes: Union[OutcomeIncludedEntityAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        The entity of an outcome, returned with ``include=entity``. Empty attributes are omitted.

        :param attributes: Attributes of an entity.
        :type attributes: OutcomeIncludedEntityAttributes, optional

        :param id: The entity reference, such as ``service:default/my-service``.
        :type id: str

        :param type: Entity resource type.
        :type type: EntityResponseDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
