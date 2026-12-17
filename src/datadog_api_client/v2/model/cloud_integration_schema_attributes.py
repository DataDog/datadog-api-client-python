# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CloudIntegrationSchemaAttributes(ModelNormal):
    validations = {
        "source_type_id": {
            "inclusive_maximum": 2147483647,
        },
    }

    @cached_property
    def openapi_types(_):
        return {
            "schema": (dict,),
            "source_type_id": (int,),
        }

    attribute_map = {
        "schema": "schema",
        "source_type_id": "source_type_id",
    }
    read_only_vars = {
        "schema",
        "source_type_id",
    }

    def __init__(self_, schema: dict, source_type_id: Union[int, UnsetType] = unset, **kwargs):
        """
        Attributes of a cloud integration schema.

        :param schema: Draft-07 JSON schema driving validation and UI forms for the integration's settings and secrets.
        :type schema: dict

        :param source_type_id: Numeric source type ID of the integration, for ecosystem interop.
        :type source_type_id: int, optional
        """
        if source_type_id is not unset:
            kwargs["source_type_id"] = source_type_id
        super().__init__(kwargs)

        self_.schema = schema
