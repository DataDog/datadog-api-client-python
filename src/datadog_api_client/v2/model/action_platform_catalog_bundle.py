# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Any, Dict, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    date,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.action_platform_catalog_bundle_attributes import (
        ActionPlatformCatalogBundleAttributes,
    )
    from datadog_api_client.v2.model.action_platform_catalog_bundle_type import ActionPlatformCatalogBundleType


class ActionPlatformCatalogBundle(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.action_platform_catalog_bundle_attributes import (
            ActionPlatformCatalogBundleAttributes,
        )
        from datadog_api_client.v2.model.action_platform_catalog_bundle_type import ActionPlatformCatalogBundleType

        return {
            "attributes": (ActionPlatformCatalogBundleAttributes,),
            "id": (str,),
            "meta": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "relationships": (
                {
                    str: (
                        bool,
                        date,
                        datetime,
                        dict,
                        float,
                        int,
                        list,
                        str,
                        UUID,
                        none_type,
                    )
                },
            ),
            "type": (ActionPlatformCatalogBundleType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "meta": "meta",
        "relationships": "relationships",
        "type": "type",
    }

    def __init__(
        self_,
        attributes: ActionPlatformCatalogBundleAttributes,
        id: str,
        type: ActionPlatformCatalogBundleType,
        meta: Union[Dict[str, Any], UnsetType] = unset,
        relationships: Union[Dict[str, Any], UnsetType] = unset,
        **kwargs,
    ):
        """
        Action bundle resource.

        :param attributes: Action bundle attributes. Property names use camel case.
        :type attributes: ActionPlatformCatalogBundleAttributes

        :param id: Resource identifier.
        :type id: str

        :param meta: Resource metadata.
        :type meta: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param relationships: Related resource identifiers.
        :type relationships: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, optional

        :param type: Bundle resource type returned by the catalog API.
        :type type: ActionPlatformCatalogBundleType
        """
        if meta is not unset:
            kwargs["meta"] = meta
        if relationships is not unset:
            kwargs["relationships"] = relationships
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
