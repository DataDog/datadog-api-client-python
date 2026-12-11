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
    from datadog_api_client_security_detection.v2.model.suppression_version_history import SuppressionVersionHistory
    from datadog_api_client_security_detection.v2.model.get_suppression_version_history_data_type import (
        GetSuppressionVersionHistoryDataType,
    )


class GetSuppressionVersionHistoryData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.suppression_version_history import SuppressionVersionHistory
        from datadog_api_client_security_detection.v2.model.get_suppression_version_history_data_type import (
            GetSuppressionVersionHistoryDataType,
        )

        return {
            "attributes": (SuppressionVersionHistory,),
            "id": (str,),
            "type": (GetSuppressionVersionHistoryDataType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[SuppressionVersionHistory, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        type: Union[GetSuppressionVersionHistoryDataType, UnsetType] = unset,
        **kwargs,
    ):
        """
        Data for the suppression version history.

        :param attributes: Response object containing the version history of a suppression.
        :type attributes: SuppressionVersionHistory, optional

        :param id: ID of the suppression.
        :type id: str, optional

        :param type: Type of data.
        :type type: GetSuppressionVersionHistoryDataType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
