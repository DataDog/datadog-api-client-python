# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.dem_inferred_journey_candidate_attributes import (
        DemInferredJourneyCandidateAttributes,
    )
    from datadog_api_client.v2.model.dem_journey_type import DemJourneyType


class DemInferredJourneyCandidateData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.dem_inferred_journey_candidate_attributes import (
            DemInferredJourneyCandidateAttributes,
        )
        from datadog_api_client.v2.model.dem_journey_type import DemJourneyType

        return {
            "attributes": (DemInferredJourneyCandidateAttributes,),
            "id": (str,),
            "type": (DemJourneyType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "id": "id",
        "type": "type",
    }

    def __init__(self_, attributes: DemInferredJourneyCandidateAttributes, id: str, type: DemJourneyType, **kwargs):
        """
        Data object for an inferred journey candidate.

        :param attributes: Attributes of an inferred journey candidate, including its proposed RUM predicates and nested variants, if available. A candidate isn't a saved journey.
        :type attributes: DemInferredJourneyCandidateAttributes

        :param id: The unique identifier of the inferred journey.
        :type id: str

        :param type: The type identifier for DEM journeys.
        :type type: DemJourneyType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.id = id
        self_.type = type
