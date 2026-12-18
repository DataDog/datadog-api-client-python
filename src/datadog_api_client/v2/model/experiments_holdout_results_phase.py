# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class ExperimentsHoldoutResultsPhase(ModelSimple):
    """
    Holdout analysis phase whose latest successful results to return.

    :param value: Must be one of ["preliminary", "primary"].
    :type value: str
    """

    allowed_values = {
        "preliminary",
        "primary",
    }
    PRELIMINARY: ClassVar["ExperimentsHoldoutResultsPhase"]
    PRIMARY: ClassVar["ExperimentsHoldoutResultsPhase"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


ExperimentsHoldoutResultsPhase.PRELIMINARY = ExperimentsHoldoutResultsPhase("preliminary")
ExperimentsHoldoutResultsPhase.PRIMARY = ExperimentsHoldoutResultsPhase("primary")
