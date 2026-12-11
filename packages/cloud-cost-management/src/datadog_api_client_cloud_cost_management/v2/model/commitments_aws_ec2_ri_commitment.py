# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    none_type,
    unset,
    UnsetType,
)


class CommitmentsAwsEC2RICommitment(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "availability_zone": (str,),
            "commitment_id": (str,),
            "expiration_date": (str,),
            "instance_type": (str,),
            "number_of_nfus": (float, none_type),
            "number_of_reservations": (float, none_type),
            "offering_class": (str,),
            "operating_system": (str,),
            "purchase_option": (str,),
            "region": (str,),
            "start_date": (str,),
            "term_length_months": (int,),
            "utilization": (float,),
        }

    attribute_map = {
        "availability_zone": "availability_zone",
        "commitment_id": "commitment_id",
        "expiration_date": "expiration_date",
        "instance_type": "instance_type",
        "number_of_nfus": "number_of_nfus",
        "number_of_reservations": "number_of_reservations",
        "offering_class": "offering_class",
        "operating_system": "operating_system",
        "purchase_option": "purchase_option",
        "region": "region",
        "start_date": "start_date",
        "term_length_months": "term_length_months",
        "utilization": "utilization",
    }

    def __init__(
        self_,
        commitment_id: str,
        instance_type: str,
        offering_class: str,
        operating_system: str,
        purchase_option: str,
        region: str,
        availability_zone: Union[str, UnsetType] = unset,
        expiration_date: Union[str, UnsetType] = unset,
        number_of_nfus: Union[float, none_type, UnsetType] = unset,
        number_of_reservations: Union[float, none_type, UnsetType] = unset,
        start_date: Union[str, UnsetType] = unset,
        term_length_months: Union[int, UnsetType] = unset,
        utilization: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        AWS EC2 Reserved Instance commitment details.

        :param availability_zone: The availability zone of the reservation.
        :type availability_zone: str, optional

        :param commitment_id: The unique identifier of the Reserved Instance.
        :type commitment_id: str

        :param expiration_date: The expiration date of the commitment.
        :type expiration_date: str, optional

        :param instance_type: The EC2 instance type.
        :type instance_type: str

        :param number_of_nfus: The number of Normalized Capacity Units.
        :type number_of_nfus: float, none_type, optional

        :param number_of_reservations: The number of reserved instances.
        :type number_of_reservations: float, none_type, optional

        :param offering_class: The offering class of the Reserved Instance.
        :type offering_class: str

        :param operating_system: The operating system of the Reserved Instance.
        :type operating_system: str

        :param purchase_option: The payment option for the Reserved Instance.
        :type purchase_option: str

        :param region: The AWS region of the Reserved Instance.
        :type region: str

        :param start_date: The start date of the commitment.
        :type start_date: str, optional

        :param term_length_months: The commitment term in whole months. Omitted when the term is unknown.
        :type term_length_months: int, optional

        :param utilization: The utilization percentage of the commitment, from 0 to 100.
        :type utilization: float, optional
        """
        if availability_zone is not unset:
            kwargs["availability_zone"] = availability_zone
        if expiration_date is not unset:
            kwargs["expiration_date"] = expiration_date
        if number_of_nfus is not unset:
            kwargs["number_of_nfus"] = number_of_nfus
        if number_of_reservations is not unset:
            kwargs["number_of_reservations"] = number_of_reservations
        if start_date is not unset:
            kwargs["start_date"] = start_date
        if term_length_months is not unset:
            kwargs["term_length_months"] = term_length_months
        if utilization is not unset:
            kwargs["utilization"] = utilization
        super().__init__(kwargs)

        self_.commitment_id = commitment_id
        self_.instance_type = instance_type
        self_.offering_class = offering_class
        self_.operating_system = operating_system
        self_.purchase_option = purchase_option
        self_.region = region
