# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
    UUID,
)


class SecurityAgentActionConnectionAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "connection_id": (UUID,),
            "created_at": (datetime,),
            "last_use": (datetime, none_type),
            "updated_at": (datetime,),
        }

    attribute_map = {
        "connection_id": "connection_id",
        "created_at": "created_at",
        "last_use": "last_use",
        "updated_at": "updated_at",
    }
    read_only_vars = {
        "created_at",
        "last_use",
        "updated_at",
    }

    def __init__(
        self_,
        connection_id: UUID,
        created_at: Union[datetime, UnsetType] = unset,
        last_use: Union[datetime, none_type, UnsetType] = unset,
        updated_at: Union[datetime, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an external tool action connection binding.

        :param connection_id: Workflow Automation action connection UUID bound to this external source.
        :type connection_id: UUID

        :param created_at: Timestamp when this binding was created.
        :type created_at: datetime, optional

        :param last_use: Timestamp when Bits Security Analyst last invoked this connection, or ``null`` if never used.
        :type last_use: datetime, none_type, optional

        :param updated_at: Timestamp when this binding was last updated.
        :type updated_at: datetime, optional
        """
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if last_use is not unset:
            kwargs["last_use"] = last_use
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        super().__init__(kwargs)

        self_.connection_id = connection_id
