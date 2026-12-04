# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.account_filtering_config import AccountFilteringConfig


class AwsCURConfigPostRequestAttributes(ModelNormal):
    validations = {
        "months": {
            "inclusive_maximum": 36,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.account_filtering_config import AccountFilteringConfig

        return {
            "account_filters": (AccountFilteringConfig,),
            "account_id": (str,),
            "bucket_name": (str,),
            "bucket_region": (str,),
            "months": (int,),
            "report_name": (str,),
            "report_prefix": (str,),
        }

    attribute_map = {
        "account_filters": "account_filters",
        "account_id": "account_id",
        "bucket_name": "bucket_name",
        "bucket_region": "bucket_region",
        "months": "months",
        "report_name": "report_name",
        "report_prefix": "report_prefix",
    }

    def __init__(
        self_,
        account_id: str,
        bucket_name: str,
        report_name: str,
        report_prefix: str,
        account_filters: Union[AccountFilteringConfig, UnsetType] = unset,
        bucket_region: Union[str, UnsetType] = unset,
        months: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for AWS CUR config Post Request.

        :param account_filters: The account filtering configuration.
        :type account_filters: AccountFilteringConfig, optional

        :param account_id: The AWS account ID.
        :type account_id: str

        :param bucket_name: The AWS bucket name used to store the Cost and Usage Report.
        :type bucket_name: str

        :param bucket_region: The region the bucket is located in.
        :type bucket_region: str, optional

        :param months: The month of the report.
        :type months: int, optional

        :param report_name: The name of the Cost and Usage Report.
        :type report_name: str

        :param report_prefix: The report prefix used for the Cost and Usage Report.
        :type report_prefix: str
        """
        if account_filters is not unset:
            kwargs["account_filters"] = account_filters
        if bucket_region is not unset:
            kwargs["bucket_region"] = bucket_region
        if months is not unset:
            kwargs["months"] = months
        super().__init__(kwargs)

        self_.account_id = account_id
        self_.bucket_name = bucket_name
        self_.report_name = report_name
        self_.report_prefix = report_prefix
