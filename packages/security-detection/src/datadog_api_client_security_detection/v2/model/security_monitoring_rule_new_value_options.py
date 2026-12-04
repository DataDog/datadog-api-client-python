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
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options_learning_method import (
        SecurityMonitoringRuleNewValueOptionsLearningMethod,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options_learning_threshold import (
        SecurityMonitoringRuleNewValueOptionsLearningThreshold,
    )


class SecurityMonitoringRuleNewValueOptions(ModelNormal):
    validations = {
        "forget_after": {
            "inclusive_maximum": 30,
            "inclusive_minimum": 1,
        },
        "instantaneous_baseline_timeout_minutes": {
            "inclusive_maximum": 360,
            "inclusive_minimum": 0,
        },
        "learning_duration": {
            "inclusive_maximum": 30,
            "inclusive_minimum": 0,
        },
    }

    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options_learning_method import (
            SecurityMonitoringRuleNewValueOptionsLearningMethod,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options_learning_threshold import (
            SecurityMonitoringRuleNewValueOptionsLearningThreshold,
        )

        return {
            "forget_after": (int,),
            "instantaneous_baseline": (bool,),
            "instantaneous_baseline_timeout_minutes": (int,),
            "learning_duration": (int,),
            "learning_method": (SecurityMonitoringRuleNewValueOptionsLearningMethod,),
            "learning_threshold": (SecurityMonitoringRuleNewValueOptionsLearningThreshold,),
        }

    attribute_map = {
        "forget_after": "forgetAfter",
        "instantaneous_baseline": "instantaneousBaseline",
        "instantaneous_baseline_timeout_minutes": "instantaneousBaselineTimeoutMinutes",
        "learning_duration": "learningDuration",
        "learning_method": "learningMethod",
        "learning_threshold": "learningThreshold",
    }

    def __init__(
        self_,
        forget_after: Union[int, UnsetType] = unset,
        instantaneous_baseline: Union[bool, UnsetType] = unset,
        instantaneous_baseline_timeout_minutes: Union[int, UnsetType] = unset,
        learning_duration: Union[int, UnsetType] = unset,
        learning_method: Union[SecurityMonitoringRuleNewValueOptionsLearningMethod, UnsetType] = unset,
        learning_threshold: Union[SecurityMonitoringRuleNewValueOptionsLearningThreshold, UnsetType] = unset,
        **kwargs,
    ):
        """
        Options on new value detection method.

        :param forget_after: The duration in days after which a learned value is forgotten.
        :type forget_after: int, optional

        :param instantaneous_baseline: When set to true, Datadog uses previous values that fall within the defined learning window to construct the baseline, enabling the system to establish an accurate baseline more rapidly rather than relying solely on gradual learning over time.
        :type instantaneous_baseline: bool, optional

        :param instantaneous_baseline_timeout_minutes: Maximum time in minutes to build the instantaneous baseline. Only used when ``instantaneousBaseline`` is true.
        :type instantaneous_baseline_timeout_minutes: int, optional

        :param learning_duration: The duration in days during which values are learned, and after which signals will be generated for values that
            weren't learned. If set to 0, a signal will be generated for all new values after the first value is learned.
        :type learning_duration: int, optional

        :param learning_method: The learning method used to determine when signals should be generated for values that weren't learned.
        :type learning_method: SecurityMonitoringRuleNewValueOptionsLearningMethod, optional

        :param learning_threshold: A number of occurrences after which signals will be generated for values that weren't learned.
        :type learning_threshold: SecurityMonitoringRuleNewValueOptionsLearningThreshold, optional
        """
        if forget_after is not unset:
            kwargs["forget_after"] = forget_after
        if instantaneous_baseline is not unset:
            kwargs["instantaneous_baseline"] = instantaneous_baseline
        if instantaneous_baseline_timeout_minutes is not unset:
            kwargs["instantaneous_baseline_timeout_minutes"] = instantaneous_baseline_timeout_minutes
        if learning_duration is not unset:
            kwargs["learning_duration"] = learning_duration
        if learning_method is not unset:
            kwargs["learning_method"] = learning_method
        if learning_threshold is not unset:
            kwargs["learning_threshold"] = learning_threshold
        super().__init__(kwargs)
