# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures


class FleetAccessScopeAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.fleet_access_scope_features import FleetAccessScopeFeatures

        return {
            "created_at": (datetime,),
            "created_by": (str,),
            "description": (str,),
            "features": (FleetAccessScopeFeatures,),
            "query": (str,),
            "updated_at": (datetime,),
            "updated_by": (str,),
        }

    attribute_map = {
        "created_at": "created_at",
        "created_by": "created_by",
        "description": "description",
        "features": "features",
        "query": "query",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
    }

    def __init__(
        self_,
        created_at: datetime,
        description: str,
        features: FleetAccessScopeFeatures,
        query: str,
        updated_at: datetime,
        created_by: Union[str, UnsetType] = unset,
        updated_by: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an access scope.

        :param created_at: Time the scope was created.
        :type created_at: datetime

        :param created_by: Handle of the user who created the scope.
        :type created_by: str, optional

        :param description: Human-readable name of the access scope.
        :type description: str

        :param features: Deployment kinds governed by the access scope.
        :type features: FleetAccessScopeFeatures

        :param query: Fleet query defining which hosts belong to the scope. An empty string matches every Agent.
        :type query: str

        :param updated_at: Time the scope was last updated.
        :type updated_at: datetime

        :param updated_by: Handle of the user who last updated the scope.
        :type updated_by: str, optional
        """
        if created_by is not unset:
            kwargs["created_by"] = created_by
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.description = description
        self_.features = features
        self_.query = query
        self_.updated_at = updated_at
