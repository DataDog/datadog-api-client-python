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
    from datadog_api_client_rum.v2.model.rum_recovery_cancel_status import RumRecoveryCancelStatus


class RumRecoveryCancelAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_rum.v2.model.rum_recovery_cancel_status import RumRecoveryCancelStatus

        return {
            "status": (RumRecoveryCancelStatus,),
        }

    attribute_map = {
        "status": "status",
    }

    def __init__(self_, status: RumRecoveryCancelStatus, **kwargs):
        """
        Batch cancellation.

        :param status: Requested cancellation state.
        :type status: RumRecoveryCancelStatus
        """
        super().__init__(kwargs)

        self_.status = status
