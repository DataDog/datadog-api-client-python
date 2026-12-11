# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_actions.v2.model.datastore_data import DatastoreData


class DatastoreArray(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.datastore_data import DatastoreData

        return {
            "data": ([DatastoreData],),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: List[DatastoreData], **kwargs):
        """
        A collection of datastores returned by list operations.

        :param data: An array of datastore objects containing their configurations and metadata.
        :type data: [DatastoreData]
        """
        super().__init__(kwargs)

        self_.data = data
