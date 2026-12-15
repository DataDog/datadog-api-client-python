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
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client_experiments.v2.model.experiments_public_protocol_list_response_data_attributes import (
        ExperimentsPublicProtocolListResponseDataAttributes,
    )
    from datadog_api_client_experiments.v2.model.experiments_public_protocol_response_data_type import (
        ExperimentsPublicProtocolResponseDataType,
    )


class ExperimentsPublicProtocolListResponseData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_experiments.v2.model.experiments_public_protocol_list_response_data_attributes import (
            ExperimentsPublicProtocolListResponseDataAttributes,
        )
        from datadog_api_client_experiments.v2.model.experiments_public_protocol_response_data_type import (
            ExperimentsPublicProtocolResponseDataType,
        )

        return {
            "attributes": (ExperimentsPublicProtocolListResponseDataAttributes,),
            "id": (UUID,),
            "type": (ExperimentsPublicProtocolResponseDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        id: UUID,
        type: ExperimentsPublicProtocolResponseDataType,
        attributes: Union[ExperimentsPublicProtocolListResponseDataAttributes, UnsetType] = unset,
        **kwargs,
    ):
        """
        JSON:API resource containing the protocol identity and fields.

        :param attributes: Summary of the protocol and its selected subject type and primary metric.
        :type attributes: ExperimentsPublicProtocolListResponseDataAttributes, optional

        :param id: ID of the protocol.
        :type id: UUID

        :param type: Protocols resource type.
        :type type: ExperimentsPublicProtocolResponseDataType
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        super().__init__(kwargs)

        self_.id = id
        self_.type = type
