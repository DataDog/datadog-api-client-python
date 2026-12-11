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
    from datadog_api_client_rum.v2.model.rum_retention_filter_attributes import RumRetentionFilterAttributes
    from datadog_api_client_rum.v2.model.rum_retention_filter_meta import RumRetentionFilterMeta
    from datadog_api_client_rum.v2.model.rum_retention_filter_type import RumRetentionFilterType


class RumRetentionFilterData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_retention_filter_attributes import RumRetentionFilterAttributes
        from datadog_api_client_rum.v2.model.rum_retention_filter_meta import RumRetentionFilterMeta
        from datadog_api_client_rum.v2.model.rum_retention_filter_type import RumRetentionFilterType

        return {
            "attributes": (RumRetentionFilterAttributes,),
            "id": (str,),
            "meta": (RumRetentionFilterMeta,),
            "type": (RumRetentionFilterType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "meta": "meta",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: Union[RumRetentionFilterAttributes, UnsetType] = unset,
        id: Union[str, UnsetType] = unset,
        meta: Union[RumRetentionFilterMeta, UnsetType] = unset,
        type: Union[RumRetentionFilterType, UnsetType] = unset,
        **kwargs,
    ):
        """
        The RUM retention filter.

        :param attributes: The object describing attributes of a RUM retention filter.
        :type attributes: RumRetentionFilterAttributes, optional

        :param id: ID of retention filter in UUID.
        :type id: str, optional

        :param meta: Metadata about the retention filter.
        :type meta: RumRetentionFilterMeta, optional

        :param type: The type of the resource. The value should always be retention_filters.
        :type type: RumRetentionFilterType, optional
        """
        if attributes is not unset:
            kwargs["attributes"] = attributes
        if id is not unset:
            kwargs["id"] = id
        if meta is not unset:
            kwargs["meta"] = meta
        if type is not unset:
            kwargs["type"] = type
        super().__init__(kwargs)
