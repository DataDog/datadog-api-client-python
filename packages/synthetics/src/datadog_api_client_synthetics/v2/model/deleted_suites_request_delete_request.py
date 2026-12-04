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
    from datadog_api_client_synthetics.v2.model.deleted_suites_request_delete import DeletedSuitesRequestDelete


class DeletedSuitesRequestDeleteRequest(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_synthetics.v2.model.deleted_suites_request_delete import DeletedSuitesRequestDelete

        return {
            "data": (DeletedSuitesRequestDelete,),
        }

    attribute_map = {
        "data": "data",
    }

    def __init__(self_, data: DeletedSuitesRequestDelete, **kwargs):
        """
        Request body for bulk deleting Synthetic test suites.

        :param data: Data object for a bulk delete Synthetic test suites request.
        :type data: DeletedSuitesRequestDelete
        """
        super().__init__(kwargs)

        self_.data = data
