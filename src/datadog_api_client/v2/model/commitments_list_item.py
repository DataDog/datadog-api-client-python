# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class CommitmentsListItem(ModelComposed):
    def __init__(self, **kwargs):
        """
        A commitment item, which varies based on the provider, product, and commitment type.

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

        :param database_engine: The database engine of the Reserved Instance.
        :type database_engine: str

        :param is_multi_az: Whether the Reserved Instance is Multi-AZ.
        :type is_multi_az: bool, optional

        :param cache_engine: The cache engine type of the Reserved Instance.
        :type cache_engine: str

        :param committed_spend_per_hour: The hourly committed spend for the Savings Plan.
        :type committed_spend_per_hour: float, optional

        :param instance_type_family: The EC2 instance family covered by the Savings Plan. Returned only for EC2 Instance Savings Plans.
        :type instance_type_family: str, optional

        :param savings_plan_type: The Savings Plan type.
        :type savings_plan_type: str

        :param benefit_name: The display name of the Azure reservation.
        :type benefit_name: str

        :param meter_sub_category: The Azure meter sub-category for the reservation.
        :type meter_sub_category: str

        :param product: The Azure product of the reservation. Omitted when it cannot be classified.
        :type product: str, optional

        :param status: Status of an Azure VM Reserved Instance.
        :type status: CommitmentsAzureVMRIStatus

        :param cost: The purchase cost of the plan. `null` when unknown.
        :type cost: float, none_type

        :param discount: The discount on the list value of the purchased units, from 0 to 100. `null` when it cannot be derived.
        :type discount: float, none_type

        :param name: The display name of the plan.
        :type name: str

        :param purchased_units: The number of units purchased. `null` when unknown.
        :type purchased_units: float, none_type

        :param realized_savings_in_period: The savings realized during the requested time range. `null` when unknown.
        :type realized_savings_in_period: float, none_type

        :param remaining: The cost left to use at the end of the requested time range. `null` when unknown.
        :type remaining: float, none_type

        :param remaining_percent: The percentage of the cost left to use, from 0 to 100. `null` when unknown.
        :type remaining_percent: float, none_type

        :param type: The Azure meter category of the plan.
        :type type: str

        :param unit_label: The label of the purchased units. `null` when unknown.
        :type unit_label: str, none_type

        :param used: The cost used from the purchase to the end of the requested time range. `null` when unknown.
        :type used: float, none_type

        :param used_in_period: The cost used during the requested time range. `null` when unknown.
        :type used_in_period: float, none_type

        :param wasted: The cost an expired plan left unused. `0` for an active plan, and `null` when unknown.
        :type wasted: float, none_type

        :param description: The SKU description of the commitment. Omitted when the metadata export is unavailable.
        :type description: str, optional
        """
        super().__init__(kwargs)

    @cached_property
    def _composed_schemas(_):
        # we need this here to make our import statements work
        # we must store _composed_schemas in here so the code is only run
        # when we invoke this method. If we kept this at the class
        # level we would get an error because the class level
        # code would be run when this module is imported, and these composed
        # classes don't exist yet because their module has not finished
        # loading
        from datadog_api_client.v2.model.commitments_aws_ec2_ri_commitment import CommitmentsAwsEC2RICommitment
        from datadog_api_client.v2.model.commitments_aws_rdsri_commitment import CommitmentsAwsRDSRICommitment
        from datadog_api_client.v2.model.commitments_aws_elasticache_ri_commitment import (
            CommitmentsAwsElasticacheRICommitment,
        )
        from datadog_api_client.v2.model.commitments_aws_sp_commitment import CommitmentsAwsSPCommitment
        from datadog_api_client.v2.model.commitments_azure_vmri_commitment import CommitmentsAzureVMRICommitment
        from datadog_api_client.v2.model.commitments_azure_compute_sp_commitment import (
            CommitmentsAzureComputeSPCommitment,
        )
        from datadog_api_client.v2.model.commitments_azure_pre_purchase_plan_commitment import (
            CommitmentsAzurePrePurchasePlanCommitment,
        )
        from datadog_api_client.v2.model.commitments_gcp_flex_cud_commitment import CommitmentsGcpFlexCUDCommitment

        return {
            "oneOf": [
                CommitmentsAwsEC2RICommitment,
                CommitmentsAwsRDSRICommitment,
                CommitmentsAwsElasticacheRICommitment,
                CommitmentsAwsSPCommitment,
                CommitmentsAzureVMRICommitment,
                CommitmentsAzureComputeSPCommitment,
                CommitmentsAzurePrePurchasePlanCommitment,
                CommitmentsGcpFlexCUDCommitment,
            ],
        }
