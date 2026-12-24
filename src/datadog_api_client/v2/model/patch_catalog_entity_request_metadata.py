# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class PatchCatalogEntityRequestMetadata(ModelNormal):
    validations = {
        "name": {
            "min_length": 1,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "name": (str,),
            "namespace": (str, none_type),
        }

    attribute_map = {
        "name": "name",
        "namespace": "namespace",
    }

    def __init__(self_, name: str, namespace: Union[str, none_type, UnsetType] = unset, **kwargs):
        """
        Metadata fields to change. The ``name`` identifies the entity. Other fields follow the
        ``EntityV3Metadata`` schema, but all are optional and accept ``null``.

        :param name: Name of the entity to patch. It cannot be ``null``.
        :type name: str

        :param namespace: Namespace of the entity to patch. It has a default value of ``default``.
        :type namespace: str, none_type, optional
        """
        if namespace is not unset:
            kwargs["namespace"] = namespace
        super().__init__(kwargs)

        self_.name = name
