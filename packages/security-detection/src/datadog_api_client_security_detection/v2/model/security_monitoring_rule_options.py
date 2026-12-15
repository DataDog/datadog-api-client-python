# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_anomaly_detection_options import (
        SecurityMonitoringRuleAnomalyDetectionOptions,
    )
    from datadog_api_client_security_detection.v2.model.cloud_configuration_compliance_rule_options import (
        CloudConfigurationComplianceRuleOptions,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_detection_method import (
        SecurityMonitoringRuleDetectionMethod,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_evaluation_window import (
        SecurityMonitoringRuleEvaluationWindow,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_hardcoded_evaluator_type import (
        SecurityMonitoringRuleHardcodedEvaluatorType,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_impossible_travel_options import (
        SecurityMonitoringRuleImpossibleTravelOptions,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_keep_alive import (
        SecurityMonitoringRuleKeepAlive,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_max_signal_duration import (
        SecurityMonitoringRuleMaxSignalDuration,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options import (
        SecurityMonitoringRuleNewValueOptions,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_sequence_detection_options import (
        SecurityMonitoringRuleSequenceDetectionOptions,
    )
    from datadog_api_client_security_detection.v2.model.security_monitoring_rule_third_party_options import (
        SecurityMonitoringRuleThirdPartyOptions,
    )


class SecurityMonitoringRuleOptions(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_anomaly_detection_options import (
            SecurityMonitoringRuleAnomalyDetectionOptions,
        )
        from datadog_api_client_security_detection.v2.model.cloud_configuration_compliance_rule_options import (
            CloudConfigurationComplianceRuleOptions,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_detection_method import (
            SecurityMonitoringRuleDetectionMethod,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_evaluation_window import (
            SecurityMonitoringRuleEvaluationWindow,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_hardcoded_evaluator_type import (
            SecurityMonitoringRuleHardcodedEvaluatorType,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_impossible_travel_options import (
            SecurityMonitoringRuleImpossibleTravelOptions,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_keep_alive import (
            SecurityMonitoringRuleKeepAlive,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_max_signal_duration import (
            SecurityMonitoringRuleMaxSignalDuration,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_new_value_options import (
            SecurityMonitoringRuleNewValueOptions,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_sequence_detection_options import (
            SecurityMonitoringRuleSequenceDetectionOptions,
        )
        from datadog_api_client_security_detection.v2.model.security_monitoring_rule_third_party_options import (
            SecurityMonitoringRuleThirdPartyOptions,
        )

        return {
            "anomaly_detection_options": (SecurityMonitoringRuleAnomalyDetectionOptions,),
            "compliance_rule_options": (CloudConfigurationComplianceRuleOptions,),
            "decrease_criticality_based_on_env": (bool,),
            "detection_method": (SecurityMonitoringRuleDetectionMethod,),
            "evaluation_window": (SecurityMonitoringRuleEvaluationWindow,),
            "hardcoded_evaluator_type": (SecurityMonitoringRuleHardcodedEvaluatorType,),
            "impossible_travel_options": (SecurityMonitoringRuleImpossibleTravelOptions,),
            "keep_alive": (SecurityMonitoringRuleKeepAlive,),
            "max_signal_duration": (SecurityMonitoringRuleMaxSignalDuration,),
            "new_value_options": (SecurityMonitoringRuleNewValueOptions,),
            "related_signals_fields": ([str],),
            "sequence_detection_options": (SecurityMonitoringRuleSequenceDetectionOptions,),
            "third_party_rule_options": (SecurityMonitoringRuleThirdPartyOptions,),
        }

    attribute_map = {
        "anomaly_detection_options": "anomalyDetectionOptions",
        "compliance_rule_options": "complianceRuleOptions",
        "decrease_criticality_based_on_env": "decreaseCriticalityBasedOnEnv",
        "detection_method": "detectionMethod",
        "evaluation_window": "evaluationWindow",
        "hardcoded_evaluator_type": "hardcodedEvaluatorType",
        "impossible_travel_options": "impossibleTravelOptions",
        "keep_alive": "keepAlive",
        "max_signal_duration": "maxSignalDuration",
        "new_value_options": "newValueOptions",
        "related_signals_fields": "relatedSignalsFields",
        "sequence_detection_options": "sequenceDetectionOptions",
        "third_party_rule_options": "thirdPartyRuleOptions",
    }

    def __init__(
        self_,
        anomaly_detection_options: Union[SecurityMonitoringRuleAnomalyDetectionOptions, UnsetType] = unset,
        compliance_rule_options: Union[CloudConfigurationComplianceRuleOptions, UnsetType] = unset,
        decrease_criticality_based_on_env: Union[bool, UnsetType] = unset,
        detection_method: Union[SecurityMonitoringRuleDetectionMethod, UnsetType] = unset,
        evaluation_window: Union[SecurityMonitoringRuleEvaluationWindow, UnsetType] = unset,
        hardcoded_evaluator_type: Union[SecurityMonitoringRuleHardcodedEvaluatorType, UnsetType] = unset,
        impossible_travel_options: Union[SecurityMonitoringRuleImpossibleTravelOptions, UnsetType] = unset,
        keep_alive: Union[SecurityMonitoringRuleKeepAlive, UnsetType] = unset,
        max_signal_duration: Union[SecurityMonitoringRuleMaxSignalDuration, UnsetType] = unset,
        new_value_options: Union[SecurityMonitoringRuleNewValueOptions, UnsetType] = unset,
        related_signals_fields: Union[List[str], UnsetType] = unset,
        sequence_detection_options: Union[SecurityMonitoringRuleSequenceDetectionOptions, UnsetType] = unset,
        third_party_rule_options: Union[SecurityMonitoringRuleThirdPartyOptions, UnsetType] = unset,
        **kwargs,
    ):
        """
        Options.

        :param anomaly_detection_options: Options on anomaly detection method.
        :type anomaly_detection_options: SecurityMonitoringRuleAnomalyDetectionOptions, optional

        :param compliance_rule_options: Options for cloud_configuration rules.
            Fields ``resourceType`` and ``regoRule`` are mandatory when managing custom ``cloud_configuration`` rules.
        :type compliance_rule_options: CloudConfigurationComplianceRuleOptions, optional

        :param decrease_criticality_based_on_env: If true, signals in non-production environments have a lower severity than what is defined by the rule case, which can reduce signal noise.
            The severity is decreased by one level: ``CRITICAL`` in production becomes ``HIGH`` in non-production, ``HIGH`` becomes ``MEDIUM`` and so on. ``INFO`` remains ``INFO``.
            The decrement is applied when the environment tag of the signal starts with ``staging`` , ``test`` or ``dev``.
        :type decrease_criticality_based_on_env: bool, optional

        :param detection_method: The detection method.
        :type detection_method: SecurityMonitoringRuleDetectionMethod, optional

        :param evaluation_window: A time window is specified to match when at least one of the cases matches true. This is a sliding window
            and evaluates in real time. For third party detection method, this field is not used.
        :type evaluation_window: SecurityMonitoringRuleEvaluationWindow, optional

        :param hardcoded_evaluator_type: Hardcoded evaluator type.
        :type hardcoded_evaluator_type: SecurityMonitoringRuleHardcodedEvaluatorType, optional

        :param impossible_travel_options: Options on impossible travel detection method.
        :type impossible_travel_options: SecurityMonitoringRuleImpossibleTravelOptions, optional

        :param keep_alive: Once a signal is generated, the signal will remain "open" if a case is matched at least once within
            this keep alive window. For third party detection method, this field is not used.
        :type keep_alive: SecurityMonitoringRuleKeepAlive, optional

        :param max_signal_duration: A signal will "close" regardless of the query being matched once the time exceeds the maximum duration.
            This time is calculated from the first seen timestamp.
        :type max_signal_duration: SecurityMonitoringRuleMaxSignalDuration, optional

        :param new_value_options: Options on new value detection method.
        :type new_value_options: SecurityMonitoringRuleNewValueOptions, optional

        :param related_signals_fields: Fields that Datadog uses to find signals related to the signals the rule generated.
        :type related_signals_fields: [str], optional

        :param sequence_detection_options: Options on sequence detection method.
        :type sequence_detection_options: SecurityMonitoringRuleSequenceDetectionOptions, optional

        :param third_party_rule_options: Options on third party detection method.
        :type third_party_rule_options: SecurityMonitoringRuleThirdPartyOptions, optional
        """
        if anomaly_detection_options is not unset:
            kwargs["anomaly_detection_options"] = anomaly_detection_options
        if compliance_rule_options is not unset:
            kwargs["compliance_rule_options"] = compliance_rule_options
        if decrease_criticality_based_on_env is not unset:
            kwargs["decrease_criticality_based_on_env"] = decrease_criticality_based_on_env
        if detection_method is not unset:
            kwargs["detection_method"] = detection_method
        if evaluation_window is not unset:
            kwargs["evaluation_window"] = evaluation_window
        if hardcoded_evaluator_type is not unset:
            kwargs["hardcoded_evaluator_type"] = hardcoded_evaluator_type
        if impossible_travel_options is not unset:
            kwargs["impossible_travel_options"] = impossible_travel_options
        if keep_alive is not unset:
            kwargs["keep_alive"] = keep_alive
        if max_signal_duration is not unset:
            kwargs["max_signal_duration"] = max_signal_duration
        if new_value_options is not unset:
            kwargs["new_value_options"] = new_value_options
        if related_signals_fields is not unset:
            kwargs["related_signals_fields"] = related_signals_fields
        if sequence_detection_options is not unset:
            kwargs["sequence_detection_options"] = sequence_detection_options
        if third_party_rule_options is not unset:
            kwargs["third_party_rule_options"] = third_party_rule_options
        super().__init__(kwargs)
