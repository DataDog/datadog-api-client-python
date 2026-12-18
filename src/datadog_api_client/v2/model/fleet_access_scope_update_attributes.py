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
    from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures


class FleetAccessScopeUpdateAttributes(ModelNormal):
    validations = {
        "description": {
            "max_length": 255,
        },
        "query": {
            "max_length": 2048,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures

        return {
            "description": (str,),
            "features": (FleetAccessScopeFeatures,),
            "query": (str,),
        }

    attribute_map = {
        "description": "description",
        "features": "features",
        "query": "query",
    }

    def __init__(
        self_,
        description: Union[str, UnsetType] = unset,
        features: Union[FleetAccessScopeFeatures, UnsetType] = unset,
        query: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes to update. Omitted attributes keep their current value.

        :param description: Human-readable name of the scope. Trimmed, non-empty, at most 255 characters, no control characters.
        :type description: str, optional

        :param features: Deployment kinds governed by the access scope.
        :type features: FleetAccessScopeFeatures, optional

        :param query: Fleet query defining which Agents belong to the scope. At most 2048 bytes. An empty string matches every Agent.
        :type query: str, optional
        """
        if description is not unset:
            kwargs["description"] = description
        if features is not unset:
            kwargs["features"] = features
        if query is not unset:
            kwargs["query"] = query
        super().__init__(kwargs)
