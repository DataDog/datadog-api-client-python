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
    from datadog_api_client_actions.v2.model.upsert_form_version_data_attributes import UpsertFormVersionDataAttributes
    from datadog_api_client_actions.v2.model.form_version_type import FormVersionType


class UpsertFormVersionData(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_actions.v2.model.upsert_form_version_data_attributes import (
            UpsertFormVersionDataAttributes,
        )
        from datadog_api_client_actions.v2.model.form_version_type import FormVersionType

        return {
            "attributes": (UpsertFormVersionDataAttributes,),
            "type": (FormVersionType,),
        }

    attribute_map = {
        "attributes": "attributes",
        "type": "type",
    }

    def __init__(self_, attributes: UpsertFormVersionDataAttributes, type: FormVersionType, **kwargs):
        """
        The data for creating or updating a form version.

        :param attributes: The attributes for creating or updating a form version.
        :type attributes: UpsertFormVersionDataAttributes

        :param type: The resource type for a form version.
        :type type: FormVersionType
        """
        super().__init__(kwargs)

        self_.attributes = attributes
        self_.type = type
