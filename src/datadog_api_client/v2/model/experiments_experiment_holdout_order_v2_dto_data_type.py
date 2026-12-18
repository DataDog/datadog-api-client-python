# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsExperimentHoldoutOrderV2DTODataType(ModelSimple):
    """
    Experiment holdout order resource type.

    :param value: If omitted defaults to "experiment-holdout-orders". Must be one of ["experiment-holdout-orders"].
    :type value: str
    """

    allowed_values = {
        "experiment-holdout-orders",
    }
    EXPERIMENT_HOLDOUT_ORDERS: ClassVar["ExperimentsExperimentHoldoutOrderV2DTODataType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsExperimentHoldoutOrderV2DTODataType.EXPERIMENT_HOLDOUT_ORDERS = (
    ExperimentsExperimentHoldoutOrderV2DTODataType("experiment-holdout-orders")
)
