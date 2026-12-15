# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class CommitmentsProvider(ModelSimple):
    """
    Cloud provider for commitment programs.

    :param value: Must be one of ["aws", "azure", "gcp"].
    :type value: str
    """

    allowed_values = {
        "aws",
        "azure",
        "gcp",
    }
    AWS: ClassVar["CommitmentsProvider"]
    AZURE: ClassVar["CommitmentsProvider"]
    GCP: ClassVar["CommitmentsProvider"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


CommitmentsProvider.AWS = CommitmentsProvider("aws")
CommitmentsProvider.AZURE = CommitmentsProvider("azure")
CommitmentsProvider.GCP = CommitmentsProvider("gcp")
