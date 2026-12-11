# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class FindingNotificationPreviewStatus(ModelSimple):
    """
    The notification status for the given finding type. `success` means a matching finding was found and the test notification was queued. `default` means no matching finding was found and a placeholder test notification was queued instead. `error` means the test notification couldn't be built or queued. A queued notification can still fail to reach its target later; the response doesn't report it.

    :param value: Must be one of ["success", "default", "error"].
    :type value: str
    """

    allowed_values = {
        "success",
        "default",
        "error",
    }
    SUCCESS: ClassVar["FindingNotificationPreviewStatus"]
    DEFAULT: ClassVar["FindingNotificationPreviewStatus"]
    ERROR: ClassVar["FindingNotificationPreviewStatus"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


FindingNotificationPreviewStatus.SUCCESS = FindingNotificationPreviewStatus("success")
FindingNotificationPreviewStatus.DEFAULT = FindingNotificationPreviewStatus("default")
FindingNotificationPreviewStatus.ERROR = FindingNotificationPreviewStatus("error")
