# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, TYPE_CHECKING

from datadog_api_client_core.model_utils import (
    ModelNormal,
    cached_property,
)


if TYPE_CHECKING:
    from datadog_api_client_cloud_cost_management.v2.model.cost_recommendation_window import CostRecommendationWindow


class RecommendationsAggregateResponseMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.cost_recommendation_window import (
            CostRecommendationWindow,
        )

        return {
            "approximate": (bool,),
            "missing_computes": ([str],),
            "recently_changed": (int,),
            "view": (str,),
            "window": (CostRecommendationWindow,),
        }

    attribute_map = {
        "approximate": "approximate",
        "missing_computes": "missing_computes",
        "recently_changed": "recently_changed",
        "view": "view",
        "window": "window",
    }

    def __init__(
        self_,
        approximate: bool,
        missing_computes: List[str],
        recently_changed: int,
        view: str,
        window: CostRecommendationWindow,
        **kwargs,
    ):
        """
        Metadata about the aggregation.

        :param approximate: True when some buckets were dropped while aggregating, so values and the choice of top buckets
            may be approximate.
        :type approximate: bool

        :param missing_computes: Outputs of computes that have no value in any bucket.
        :type missing_computes: [str]

        :param recently_changed: Number of recommendations matching the filter whose status changed in the last few minutes, for
            example through a dismissal or a work item update. The buckets use the recorded status, which can
            lag by up to about 3 minutes, so up to this many recommendations may be counted under their
            previous status. ``0`` means the buckets agree with the live status. Always ``0`` when the time range
            doesn't include the latest generation. When ``filter`` mentions status, dismissal, or work item
            attributes (text containing ``status`` , ``dismiss`` , or ``work_item`` , such as ``@status`` or
            ``@is_dismissed`` ), the filter isn't applied to this count, which then covers every recently changed recommendation in the latest
            generation of the time range, so it is an upper bound.
        :type recently_changed: int

        :param view: The status view applied to the recommendations.
        :type view: str

        :param window: The time range read: the request's ``from`` and ``to`` resolved to the millisecond (a fractional
            time rounds up), or their defaults. The range includes the events with ``from`` <= timestamp < ``to``.
        :type window: CostRecommendationWindow
        """
        super().__init__(kwargs)

        self_.approximate = approximate
        self_.missing_computes = missing_computes
        self_.recently_changed = recently_changed
        self_.view = view
        self_.window = window
