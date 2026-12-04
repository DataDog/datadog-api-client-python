# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client_core.model_utils import (
    ModelSimple,
    cached_property,
)

from typing import ClassVar


class DatasetListQueryDataSourceType(ModelSimple):
    """
    Identifies this as a published-dataset list query.

    :param value: If omitted defaults to "dataset". Must be one of ["dataset"].
    :type value: str
    """

    allowed_values = {
        "dataset",
    }
    DATASET: ClassVar["DatasetListQueryDataSourceType"]

    @cached_property
    def openapi_types(_):
        return {
            "value": (str,),
        }


DatasetListQueryDataSourceType.DATASET = DatasetListQueryDataSourceType("dataset")
