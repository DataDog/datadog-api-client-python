# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
)


class SecurityMonitoringRuleHealthFieldGates(ModelNormal):
    @cached_property
    def openapi_types(_):
        return {
            "all_zero": (bool,),
            "dow_misaligned": (bool,),
            "drift": (bool,),
            "field_too_new": (bool,),
            "insufficient_activity": (bool,),
            "no_baseline": (bool,),
            "scope_self_drift": (bool,),
            "scope_self_too_new": (bool,),
            "scope_zero_trailing": (bool,),
            "trailing_silence": (bool,),
        }

    attribute_map = {
        "all_zero": "allZero",
        "dow_misaligned": "dowMisaligned",
        "drift": "drift",
        "field_too_new": "fieldTooNew",
        "insufficient_activity": "insufficientActivity",
        "no_baseline": "noBaseline",
        "scope_self_drift": "scopeSelfDrift",
        "scope_self_too_new": "scopeSelfTooNew",
        "scope_zero_trailing": "scopeZeroTrailing",
        "trailing_silence": "trailingSilence",
    }

    def __init__(
        self_,
        all_zero: bool,
        dow_misaligned: bool,
        drift: bool,
        field_too_new: bool,
        insufficient_activity: bool,
        no_baseline: bool,
        scope_self_drift: bool,
        scope_self_too_new: bool,
        scope_zero_trailing: bool,
        trailing_silence: bool,
        **kwargs,
    ):
        """
        The drift gates evaluated on the field, each ``true`` when the gate fired. Only present when
        ``includeFieldGates`` is ``true``.

        :param all_zero: The field did not appear in any log of the period.
        :type all_zero: bool

        :param dow_misaligned: The drift is explained by a day-of-week pattern.
        :type dow_misaligned: bool

        :param drift: The field's log volume drifted from its baseline.
        :type drift: bool

        :param field_too_new: The field is too new to have a baseline.
        :type field_too_new: bool

        :param insufficient_activity: The field has too little activity to detect drift.
        :type insufficient_activity: bool

        :param no_baseline: The field has no baseline to compare against.
        :type no_baseline: bool

        :param scope_self_drift: The whole scope's log volume drifted from its baseline.
        :type scope_self_drift: bool

        :param scope_self_too_new: The scope is too new to have a baseline.
        :type scope_self_too_new: bool

        :param scope_zero_trailing: The whole scope stopped receiving logs recently.
        :type scope_zero_trailing: bool

        :param trailing_silence: The field stopped appearing in recent logs.
        :type trailing_silence: bool
        """
        super().__init__(kwargs)

        self_.all_zero = all_zero
        self_.dow_misaligned = dow_misaligned
        self_.drift = drift
        self_.field_too_new = field_too_new
        self_.insufficient_activity = insufficient_activity
        self_.no_baseline = no_baseline
        self_.scope_self_drift = scope_self_drift
        self_.scope_self_too_new = scope_self_too_new
        self_.scope_zero_trailing = scope_zero_trailing
        self_.trailing_silence = trailing_silence
