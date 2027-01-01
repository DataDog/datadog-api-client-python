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
    from datadog_api_client.v1_20270101.model.events_data_extraction_extraction import EventsDataExtractionExtraction


class EventsDataExtraction(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v1_20270101.model.events_data_extraction_extraction import (
            EventsDataExtractionExtraction,
        )

        return {
            "column": (str,),
            "extraction": (EventsDataExtractionExtraction,),
        }

    attribute_map = {
        "column": "column",
        "extraction": "extraction",
    }

    def __init__(self_, column: str, extraction: EventsDataExtractionExtraction, **kwargs):
        """
        Data extraction rule for parsing fields from event attributes.

        Supports two extraction modes:

        * **Grok extraction** ( ``type: 'grokExtraction'`` ): Parsing rules follow Grok syntax, for example ``%{date("yyyy-MM-dd"):date} user %{number:user_id} order %{word:status}``.
        * **Regex extraction** ( ``type: 'regexExtraction'`` ): Regular expressions with named capture groups, for example ``(?<user_id>\d+) order (?<status>\w+)``.

        :param column: Column the expression will be run against. eg "message"
        :type column: str

        :param extraction: Events Data Extraction Extraction.
        :type extraction: EventsDataExtractionExtraction
        """
        super().__init__(kwargs)

        self_.column = column
        self_.extraction = extraction
