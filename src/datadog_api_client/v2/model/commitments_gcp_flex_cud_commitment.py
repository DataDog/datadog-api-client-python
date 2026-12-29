# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


class CommitmentsGcpFlexCUDCommitment(ModelNormal):
    @cached_property
    def additional_properties_type(_):
        return None

    @cached_property
    def openapi_types(_):
        return {
            "commitment_id": (str,),
            "committed_spend_per_hour": (float,),
            "description": (str,),
            "expiration_date": (str,),
            "start_date": (str,),
            "term_length_months": (int,),
            "utilization": (float,),
        }

    attribute_map = {
        "commitment_id": "commitment_id",
        "committed_spend_per_hour": "committed_spend_per_hour",
        "description": "description",
        "expiration_date": "expiration_date",
        "start_date": "start_date",
        "term_length_months": "term_length_months",
        "utilization": "utilization",
    }

    def __init__(
        self_,
        commitment_id: str,
        committed_spend_per_hour: Union[float, UnsetType] = unset,
        description: Union[str, UnsetType] = unset,
        expiration_date: Union[str, UnsetType] = unset,
        start_date: Union[str, UnsetType] = unset,
        term_length_months: Union[int, UnsetType] = unset,
        utilization: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        GCP Flex committed use discount details.

        :param commitment_id: The unique identifier of the commitment.
        :type commitment_id: str

        :param committed_spend_per_hour: The hourly committed spend for the commitment. Omitted when the metadata export is unavailable.
        :type committed_spend_per_hour: float, optional

        :param description: The SKU description of the commitment. Omitted when the metadata export is unavailable.
        :type description: str, optional

        :param expiration_date: The expiration date of the commitment. Omitted when unknown.
        :type expiration_date: str, optional

        :param start_date: The start date of the commitment. Omitted when unknown.
        :type start_date: str, optional

        :param term_length_months: The commitment term in whole months. Omitted when the term is unknown.
        :type term_length_months: int, optional

        :param utilization: The utilization percentage of the commitment, from 0 to 100.
        :type utilization: float, optional
        """
        if committed_spend_per_hour is not unset:
            kwargs["committed_spend_per_hour"] = committed_spend_per_hour
        if description is not unset:
            kwargs["description"] = description
        if expiration_date is not unset:
            kwargs["expiration_date"] = expiration_date
        if start_date is not unset:
            kwargs["start_date"] = start_date
        if term_length_months is not unset:
            kwargs["term_length_months"] = term_length_months
        if utilization is not unset:
            kwargs["utilization"] = utilization
        super().__init__(kwargs)

        self_.commitment_id = commitment_id
