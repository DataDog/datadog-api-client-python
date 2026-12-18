# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.experiments_analysis_plan_write_v2_request_data_attributes_bayesian_prior import (
        ExperimentsAnalysisPlanWriteV2RequestDataAttributesBayesianPrior,
    )
    from datadog_api_client.v2.model.experiments_analysis_plan_v2_dto_data_attributes_confidence_interval_method import (
        ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,
    )


class ExperimentsHoldoutAnalysisPlanV2Attributes(ModelNormal):
    validations = {
        "confidence_level": {
            "exclusive_maximum": 1,
            "exclusive_minimum": 0.5,
        },
        "preferential_bonferroni_primary_metric_weight": {
            "exclusive_maximum": 1,
            "exclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.experiments_analysis_plan_write_v2_request_data_attributes_bayesian_prior import (
            ExperimentsAnalysisPlanWriteV2RequestDataAttributesBayesianPrior,
        )
        from datadog_api_client.v2.model.experiments_analysis_plan_v2_dto_data_attributes_confidence_interval_method import (
            ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,
        )

        return {
            "bayesian_prior": (ExperimentsAnalysisPlanWriteV2RequestDataAttributesBayesianPrior,),
            "confidence_interval_method": (ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod,),
            "confidence_level": (float,),
            "is_cuped_enabled": (bool,),
            "is_multiple_testing_correction_enabled": (bool,),
            "preferential_bonferroni_primary_metric_weight": (float,),
        }

    attribute_map = {
        "bayesian_prior": "bayesian_prior",
        "confidence_interval_method": "confidence_interval_method",
        "confidence_level": "confidence_level",
        "is_cuped_enabled": "is_cuped_enabled",
        "is_multiple_testing_correction_enabled": "is_multiple_testing_correction_enabled",
        "preferential_bonferroni_primary_metric_weight": "preferential_bonferroni_primary_metric_weight",
    }

    def __init__(
        self_,
        bayesian_prior: Union[ExperimentsAnalysisPlanWriteV2RequestDataAttributesBayesianPrior, UnsetType] = unset,
        confidence_interval_method: Union[
            ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod, UnsetType
        ] = unset,
        confidence_level: Union[float, UnsetType] = unset,
        is_cuped_enabled: Union[bool, UnsetType] = unset,
        is_multiple_testing_correction_enabled: Union[bool, UnsetType] = unset,
        preferential_bonferroni_primary_metric_weight: Union[float, UnsetType] = unset,
        **kwargs,
    ):
        """
        Shared statistical analysis settings for both holdout phases.

        :param bayesian_prior: Parameters of the prior distribution to use for Bayesian analysis.
        :type bayesian_prior: ExperimentsAnalysisPlanWriteV2RequestDataAttributesBayesianPrior, optional

        :param confidence_interval_method: Statistical method used to calculate the experiment results.
        :type confidence_interval_method: ExperimentsAnalysisPlanV2DTODataAttributesConfidenceIntervalMethod, optional

        :param confidence_level: Statistical confidence level, greater than 0.5 and less than 1.
        :type confidence_level: float, optional

        :param is_cuped_enabled: Whether CUPED variance reduction is enabled.
        :type is_cuped_enabled: bool, optional

        :param is_multiple_testing_correction_enabled: Whether preferential Bonferroni multiple testing correction is enabled.
        :type is_multiple_testing_correction_enabled: bool, optional

        :param preferential_bonferroni_primary_metric_weight: Weight assigned to the primary metric for preferential Bonferroni correction, greater than 0 and less than 1.
        :type preferential_bonferroni_primary_metric_weight: float, optional
        """
        if bayesian_prior is not unset:
            kwargs["bayesian_prior"] = bayesian_prior
        if confidence_interval_method is not unset:
            kwargs["confidence_interval_method"] = confidence_interval_method
        if confidence_level is not unset:
            kwargs["confidence_level"] = confidence_level
        if is_cuped_enabled is not unset:
            kwargs["is_cuped_enabled"] = is_cuped_enabled
        if is_multiple_testing_correction_enabled is not unset:
            kwargs["is_multiple_testing_correction_enabled"] = is_multiple_testing_correction_enabled
        if preferential_bonferroni_primary_metric_weight is not unset:
            kwargs["preferential_bonferroni_primary_metric_weight"] = preferential_bonferroni_primary_metric_weight
        super().__init__(kwargs)
