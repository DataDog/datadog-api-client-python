# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CreateMaintenanceRequestDataAttributesUpdatesItemsStatus(ModelSimple):
    """
    The status of a maintenance update.

    :param value: Must be one of ["in_progress", "completed"].
    :type value: str
    """

    allowed_values = {
        "in_progress",
        "completed",
    }
    IN_PROGRESS: ClassVar["CreateMaintenanceRequestDataAttributesUpdatesItemsStatus"]
    COMPLETED: ClassVar["CreateMaintenanceRequestDataAttributesUpdatesItemsStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CreateMaintenanceRequestDataAttributesUpdatesItemsStatus.IN_PROGRESS = (
    CreateMaintenanceRequestDataAttributesUpdatesItemsStatus("in_progress")
)
CreateMaintenanceRequestDataAttributesUpdatesItemsStatus.COMPLETED = (
    CreateMaintenanceRequestDataAttributesUpdatesItemsStatus("completed")
)
