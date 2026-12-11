# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_synthetics.v2.model.suite_create_edit import SuiteCreateEdit


class SuiteCreateEditRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v2.model.suite_create_edit import SuiteCreateEdit

        return {
            "data": (SuiteCreateEdit,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: SuiteCreateEdit, **kwargs):
        """
        Request body for creating or editing a Synthetic test suite.

        :param data: Data object for creating or editing a Synthetic test suite.
        :type data: SuiteCreateEdit
        """
        super().__init__(kwargs)

        self_.data = data
