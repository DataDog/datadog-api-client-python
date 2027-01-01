# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class OutcomeIncludedEntityAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "definition_api_version": (str,),
            "definition_ingestion_source": (str,),
            "display_name": (str,),
            "kind": (str,),
            "languages": ([str],),
            "lifecycle": (str,),
            "name": (str,),
            "namespace": (str,),
            "owner": (str,),
            "tags": ([str],),
            "tier": (str,),
        }

    attribute_map = {
        "definition_api_version": "definition_api_version",
        "definition_ingestion_source": "definition_ingestion_source",
        "display_name": "display_name",
        "kind": "kind",
        "languages": "languages",
        "lifecycle": "lifecycle",
        "name": "name",
        "namespace": "namespace",
        "owner": "owner",
        "tags": "tags",
        "tier": "tier",
    }

    def __init__(
        self_,
        definition_api_version: Union[str, UnsetType] = unset,
        definition_ingestion_source: Union[str, UnsetType] = unset,
        display_name: Union[str, UnsetType] = unset,
        kind: Union[str, UnsetType] = unset,
        languages: Union[List[str], UnsetType] = unset,
        lifecycle: Union[str, UnsetType] = unset,
        name: Union[str, UnsetType] = unset,
        namespace: Union[str, UnsetType] = unset,
        owner: Union[str, UnsetType] = unset,
        tags: Union[List[str], UnsetType] = unset,
        tier: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an entity.

        :param definition_api_version: The API version of the entity definition.
        :type definition_api_version: str, optional

        :param definition_ingestion_source: How the entity definition was ingested.
        :type definition_ingestion_source: str, optional

        :param display_name: The display name of the entity.
        :type display_name: str, optional

        :param kind: The kind of the entity.
        :type kind: str, optional

        :param languages: The languages of the entity.
        :type languages: [str], optional

        :param lifecycle: The lifecycle of the entity.
        :type lifecycle: str, optional

        :param name: The name of the entity.
        :type name: str, optional

        :param namespace: The namespace of the entity.
        :type namespace: str, optional

        :param owner: The team that owns the entity.
        :type owner: str, optional

        :param tags: The tags of the entity.
        :type tags: [str], optional

        :param tier: The tier of the entity.
        :type tier: str, optional
        """
        if definition_api_version is not unset:
            kwargs["definition_api_version"] = definition_api_version
        if definition_ingestion_source is not unset:
            kwargs["definition_ingestion_source"] = definition_ingestion_source
        if display_name is not unset:
            kwargs["display_name"] = display_name
        if kind is not unset:
            kwargs["kind"] = kind
        if languages is not unset:
            kwargs["languages"] = languages
        if lifecycle is not unset:
            kwargs["lifecycle"] = lifecycle
        if name is not unset:
            kwargs["name"] = name
        if namespace is not unset:
            kwargs["namespace"] = namespace
        if owner is not unset:
            kwargs["owner"] = owner
        if tags is not unset:
            kwargs["tags"] = tags
        if tier is not unset:
            kwargs["tier"] = tier
        super().__init__(kwargs)
