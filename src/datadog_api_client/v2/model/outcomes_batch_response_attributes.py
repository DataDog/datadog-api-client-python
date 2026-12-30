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
    from datadog_api_client.v2.model.outcome_state import OutcomeState


class OutcomesBatchResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.outcome_state import OutcomeState

        return {
            "created_at": (datetime,),
            "modified_at": (datetime,),
            "remarks": (str,),
            "service_name": (str,),
            "source": (str,),
            "state": (OutcomeState,),
        }

    attribute_map = {
        "created_at": "created_at",
        "modified_at": "modified_at",
        "remarks": "remarks",
        "service_name": "service_name",
        "source": "source",
        "state": "state",
    }

    def __init__(
        self_,
        created_at: Union[datetime, UnsetType] = unset,
        modified_at: Union[datetime, UnsetType] = unset,
        remarks: Union[str, UnsetType] = unset,
        service_name: Union[str, UnsetType] = unset,
        source: Union[str, UnsetType] = unset,
        state: Union[OutcomeState, UnsetType] = unset,
        **kwargs,
    ):
        """
        The JSON:API attributes for an outcome.

        :param created_at: Creation time of the rule outcome.
        :type created_at: datetime, optional

        :param modified_at: Time of last rule outcome modification. Can be omitted.
        :type modified_at: datetime, optional

        :param remarks: Any remarks regarding the scorecard rule's evaluation, and supports HTML hyperlinks.
        :type remarks: str, optional

        :param service_name: The unique name for a service in the catalog. Use the ``entity`` relationship instead. **Deprecated**.
        :type service_name: str, optional

        :param source: What wrote the outcome: ``dd_evaluator`` (a DDSQL rule evaluation), ``dd_workflow`` (a workflow), ``dd_ui`` , ``dd_sdk`` (a Datadog API client), ``dd_terraform`` , ``api`` , ``user`` , or ``system``.
            On writes, it comes from the ``DD-Origin`` header when it holds a known value, else from the ``User-Agent`` header; it defaults to ``api``.
        :type source: str, optional

        :param state: The state of an outcome. ``n/a`` means the rule has no data for the entity; it cannot be written.
        :type state: OutcomeState, optional
        """
        if created_at is not unset:
            kwargs["created_at"] = created_at
        if modified_at is not unset:
            kwargs["modified_at"] = modified_at
        if remarks is not unset:
            kwargs["remarks"] = remarks
        if service_name is not unset:
            kwargs["service_name"] = service_name
        if source is not unset:
            kwargs["source"] = source
        if state is not unset:
            kwargs["state"] = state
        super().__init__(kwargs)
