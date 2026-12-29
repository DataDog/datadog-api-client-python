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
    from datadog_api_client.v2.model.update_catalog_entity_request_metadata import UpdateCatalogEntityRequestMetadata


class UpdateCatalogEntityRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.update_catalog_entity_request_metadata import (
            UpdateCatalogEntityRequestMetadata,
        )

        return {
            "api_version": (str,),
            "datadog": (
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
                none_type,
            ),
            "extensions": (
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
                none_type,
            ),
            "integrations": (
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
                none_type,
            ),
            "kind": (str,),
            "metadata": (UpdateCatalogEntityRequestMetadata,),
            "spec": (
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
                none_type,
            ),
        }

    attribute_map = {
        "api_version": "apiVersion",
        "datadog": "datadog",
        "extensions": "extensions",
        "integrations": "integrations",
        "kind": "kind",
        "metadata": "metadata",
        "spec": "spec",
    }

    def __init__(
        self_,
        api_version: str,
        kind: str,
        metadata: UpdateCatalogEntityRequestMetadata,
        datadog: Union[Dict[str, Any], none_type, UnsetType] = unset,
        extensions: Union[Dict[str, Any], none_type, UnsetType] = unset,
        integrations: Union[Dict[str, Any], none_type, UnsetType] = unset,
        spec: Union[Dict[str, Any], none_type, UnsetType] = unset,
        **kwargs,
    ):
        """
        Partial entity document. Only the fields in the request change.
        ``apiVersion`` , ``kind`` , ``metadata.name`` , and ``metadata.namespace`` identify the entity and cannot be ``null``.
        If you omit ``metadata.namespace`` , it defaults to ``default``. Any other field accepts ``null`` , which removes it.

        :param api_version: The schema version of the entity to patch. It must match the stored entity.
            Only ``v3`` is supported.
        :type api_version: str

        :param datadog: Datadog product fields to change. Objects merge key by key. Lists and single values are
            replaced as a whole.
        :type datadog: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, none_type, optional

        :param extensions: Custom extensions. The server replaces each extension named here as a whole and does not
            change the others. Use ``null`` to remove an extension.
        :type extensions: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, none_type, optional

        :param integrations: Integration fields to change. Objects merge key by key. Lists and single values are
            replaced as a whole.
        :type integrations: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, none_type, optional

        :param kind: The kind of the entity to patch.
        :type kind: str

        :param metadata: Metadata fields to change. The ``name`` and ``namespace`` identify the entity. Other fields follow the
            ``EntityV3Metadata`` schema, but all are optional and accept ``null``.
        :type metadata: UpdateCatalogEntityRequestMetadata

        :param spec: Kind-specific fields to change. Objects merge key by key. Lists and single values are
            replaced as a whole.
        :type spec: {str: (bool, date, datetime, dict, float, int, list, str, UUID, none_type,)}, none_type, optional
        """
        if datadog is not unset:
            kwargs["datadog"] = datadog
        if extensions is not unset:
            kwargs["extensions"] = extensions
        if integrations is not unset:
            kwargs["integrations"] = integrations
        if spec is not unset:
            kwargs["spec"] = spec
        super().__init__(kwargs)

        self_.api_version = api_version
        self_.kind = kind
        self_.metadata = metadata
