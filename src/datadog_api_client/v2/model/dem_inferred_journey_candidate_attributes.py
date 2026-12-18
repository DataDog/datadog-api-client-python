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
    from datadog_api_client.v2.model.dem_journey_rum import DemJourneyRum
    from datadog_api_client.v2.model.dem_journey_state import DemJourneyState
    from datadog_api_client.v2.model.dem_test_suite_nested import DemTestSuiteNested
    from datadog_api_client.v2.model.dem_variant import DemVariant


class DemInferredJourneyCandidateAttributes(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_journey_rum import DemJourneyRum
        from datadog_api_client.v2.model.dem_journey_state import DemJourneyState
        from datadog_api_client.v2.model.dem_test_suite_nested import DemTestSuiteNested
        from datadog_api_client.v2.model.dem_variant import DemVariant

        return {
            "created_at": (datetime,),
            "description": (str, none_type),
            "journey_rum": (DemJourneyRum,),
            "name": (str,),
            "org_id": (int,),
            "rank": (int, none_type),
            "state": (DemJourneyState,),
            "tags": ([str],),
            "test_suite": (DemTestSuiteNested,),
            "variants": ([DemVariant],),
        }

    attribute_map = {
        "created_at": "created_at",
        "description": "description",
        "journey_rum": "journey_rum",
        "name": "name",
        "org_id": "org_id",
        "rank": "rank",
        "state": "state",
        "tags": "tags",
        "test_suite": "test_suite",
        "variants": "variants",
    }
    read_only_vars = {
        "created_at",
        "org_id",
        "rank",
    }

    def __init__(
        self_,
        created_at: datetime,
        journey_rum: DemJourneyRum,
        name: str,
        org_id: int,
        tags: List[str],
        description: Union[str, none_type, UnsetType] = unset,
        rank: Union[int, none_type, UnsetType] = unset,
        state: Union[DemJourneyState, UnsetType] = unset,
        test_suite: Union[DemTestSuiteNested, UnsetType] = unset,
        variants: Union[List[DemVariant], UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes of an inferred journey candidate, including its proposed RUM predicates and nested variants, if available. A candidate isn't a saved journey.

        :param created_at: Timestamp when the inferred journey was first observed.
        :type created_at: datetime

        :param description: An optional description of the inferred journey.
        :type description: str, none_type, optional

        :param journey_rum: The saved RUM definition for a journey. ``rum_steps`` contains the ordered start and stop boundaries of the parent journey. ``variants`` contains saved named subflows and their ordered intermediate steps. Each variant applies between the parent boundaries and uses the applicable parent, node, and variant filters.
        :type journey_rum: DemJourneyRum

        :param name: The name of the inferred journey.
        :type name: str

        :param org_id: The organization ID that owns this inferred journey.
        :type org_id: int

        :param rank: Ranking score of the inferred journey candidate.
        :type rank: int, none_type, optional

        :param state: The current technical health of the journey, evaluated from its contributing signals. Technical health is separate from journey conversion and observed user outcomes. An unknown or no-data state doesn't indicate a specific cause.
        :type state: DemJourneyState, optional

        :param tags: List of tags associated with a DEM resource.
        :type tags: [str]

        :param test_suite: A test suite associated with a DEM resource.
        :type test_suite: DemTestSuiteNested, optional

        :param variants: List of variants associated with a DEM journey.
        :type variants: [DemVariant], optional
        """
        if description is not unset:
            kwargs["description"] = description
        if rank is not unset:
            kwargs["rank"] = rank
        if state is not unset:
            kwargs["state"] = state
        if test_suite is not unset:
            kwargs["test_suite"] = test_suite
        if variants is not unset:
            kwargs["variants"] = variants
        super().__init__(kwargs)

        self_.created_at = created_at
        self_.journey_rum = journey_rum
        self_.name = name
        self_.org_id = org_id
        self_.tags = tags
