# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    none_type,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.dem_user import DemUser
    from datadog_api_client.v2.model.dem_journey_rum import DemJourneyRum
    from datadog_api_client.v2.model.dem_journey_state import DemJourneyState
    from datadog_api_client.v2.model.dem_test_suite_nested import DemTestSuiteNested
    from datadog_api_client.v2.model.dem_variant import DemVariant


class DemJourneyResponseAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_user import DemUser
        from datadog_api_client.v2.model.dem_journey_rum import DemJourneyRum
        from datadog_api_client.v2.model.dem_journey_state import DemJourneyState
        from datadog_api_client.v2.model.dem_test_suite_nested import DemTestSuiteNested
        from datadog_api_client.v2.model.dem_variant import DemVariant

        return {
            "created_at": (datetime,),
            "created_by": (DemUser,),
            "description": (str, none_type),
            "journey_rum": (DemJourneyRum,),
            "name": (str,),
            "org_id": (int,),
            "state": (DemJourneyState,),
            "tags": ([str],),
            "test_suite": (DemTestSuiteNested,),
            "updated_at": (datetime, none_type),
            "updated_by": (DemUser,),
            "variants": ([DemVariant],),
        }

    attribute_map = {
        "created_at": "created_at",
        "created_by": "created_by",
        "description": "description",
        "journey_rum": "journey_rum",
        "name": "name",
        "org_id": "org_id",
        "state": "state",
        "tags": "tags",
        "test_suite": "test_suite",
        "updated_at": "updated_at",
        "updated_by": "updated_by",
        "variants": "variants",
    }
    read_only_vars = {
        "created_at",
        "org_id",
        "updated_at",
    }

    def __init__(
        self_,
        created_at: datetime,
        created_by: DemUser,
        journey_rum: DemJourneyRum,
        name: str,
        org_id: int,
        tags: List[str],
        description: Union[str, none_type, UnsetType] = unset,
        state: Union[DemJourneyState, UnsetType] = unset,
        test_suite: Union[DemTestSuiteNested, UnsetType] = unset,
        updated_at: Union[datetime, none_type, UnsetType] = unset,
        updated_by: Union[DemUser, UnsetType] = unset,
        variants: Union[List[DemVariant], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes returned in a DEM journey response. The saved RUM boundaries, global filter, and nested variants are in ``journey_rum``. ``test_suite`` contains the active Synthetic test suite associated with the journey. This field is omitted when no active suite is found or when the association can't be retrieved, so its absence doesn't confirm that the journey has no associated test suite.

        :param created_at: The timestamp when the journey was created.
        :type created_at: datetime

        :param created_by: A Datadog user associated with a DEM operation.
        :type created_by: DemUser

        :param description: An optional human-readable description of the journey.
        :type description: str, none_type, optional

        :param journey_rum: The saved RUM definition for a journey. ``rum_steps`` contains the ordered start and stop boundaries of the parent journey. ``variants`` contains saved named subflows and their ordered intermediate steps. Each variant applies between the parent boundaries and uses the applicable parent, node, and variant filters.
        :type journey_rum: DemJourneyRum

        :param name: The name of the DEM journey.
        :type name: str

        :param org_id: The organization ID that owns this journey.
        :type org_id: int

        :param state: The current technical health of the journey, evaluated from its contributing signals. Technical health is separate from journey conversion and observed user outcomes. An unknown or no-data state doesn't indicate a specific cause.
        :type state: DemJourneyState, optional

        :param tags: List of tags associated with a DEM resource.
        :type tags: [str]

        :param test_suite: A test suite associated with a DEM resource.
        :type test_suite: DemTestSuiteNested, optional

        :param updated_at: The timestamp when the journey was last updated. This field can be omitted or null.
        :type updated_at: datetime, none_type, optional

        :param updated_by: A Datadog user associated with a DEM operation.
        :type updated_by: DemUser, optional

        :param variants: List of variants associated with a DEM journey.
        :type variants: [DemVariant], optional
        """
        if description is not unset:
            kwargs["description"] = description
        if state is not unset:
            kwargs["state"] = state
        if test_suite is not unset:
            kwargs["test_suite"] = test_suite
        if updated_at is not unset:
            kwargs["updated_at"] = updated_at
        if updated_by is not unset:
            kwargs["updated_by"] = updated_by
        if variants is not unset:
            kwargs["variants"] = variants
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.created_by = created_by
        self_.journey_rum = journey_rum
        self_.name = name
        self_.org_id = org_id
        self_.tags = tags
