# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
    datetime,
    unset,
    UnsetType,
)


if TYPE_CHECKING:
    from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition_kind import (
        IssueStateChangeWatchConditionKind,
    )


class IssueStateChangeWatchCondition(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_error_tracking.v2.model.issue_state_change_watch_condition_kind import (
            IssueStateChangeWatchConditionKind,
        )

        return {
            "deadline": (datetime,),
            "duration": (str,),
            "kind": (IssueStateChangeWatchConditionKind,),
            "observed_count": (int,),
            "projection": ([str],),
            "threshold": (int,),
        }

    attribute_map = {
        "deadline": "deadline",
        "duration": "duration",
        "kind": "kind",
        "observed_count": "observed_count",
        "projection": "projection",
        "threshold": "threshold",
    }

    def __init__(
        self_,
        kind: IssueStateChangeWatchConditionKind,
        deadline: Union[datetime, UnsetType] = unset,
        duration: Union[str, UnsetType] = unset,
        observed_count: Union[int, UnsetType] = unset,
        projection: Union[List[str], UnsetType] = unset,
        threshold: Union[int, UnsetType] = unset,
        **kwargs,
    ):
        """
        A leaf condition of the watch that was met. Met conditions inside ``ANY`` and ``ALL`` are listed flat,
        and a composite that was not met contributes none of its conditions.

        :param deadline: Timestamp when the ``ELAPSED_TIME`` condition was met.
        :type deadline: datetime, optional

        :param duration: Time that must elapse for the condition to be met, as a Go duration string.
        :type duration: str, optional

        :param kind: Kind of the watch condition that was met.
        :type kind: IssueStateChangeWatchConditionKind

        :param observed_count: Count observed when the condition was met, in the same unit as ``threshold``.
        :type observed_count: int, optional

        :param projection: Attributes whose distinct values ``CARDINALITY`` counts.
        :type projection: [str], optional

        :param threshold: Number of occurrences, or of distinct values for ``CARDINALITY`` , that triggers the condition.
        :type threshold: int, optional
        """
        if deadline is not unset:
            kwargs["deadline"] = deadline
        if duration is not unset:
            kwargs["duration"] = duration
        if observed_count is not unset:
            kwargs["observed_count"] = observed_count
        if projection is not unset:
            kwargs["projection"] = projection
        if threshold is not unset:
            kwargs["threshold"] = threshold
        super().__init__(kwargs)

        self_.kind = kind
