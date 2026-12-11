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
    from datadog_api_client_cloud_cost_management.v2.model.recommendations_page_meta_page import (
        RecommendationsPageMetaPage,
    )
    from datadog_api_client_cloud_cost_management.v2.model.cost_recommendation_window import CostRecommendationWindow


class RecommendationsPageMeta(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client_cloud_cost_management.v2.model.recommendations_page_meta_page import (
            RecommendationsPageMetaPage,
        )
        from datadog_api_client_cloud_cost_management.v2.model.cost_recommendation_window import (
            CostRecommendationWindow,
        )

        return {
            "page": (RecommendationsPageMetaPage,),
            "view": (str,),
            "window": (CostRecommendationWindow,),
        }

    attribute_map = {
        "page": "page",
        "view": "view",
        "window": "window",
    }

    def __init__(
        self_,
        page: Union[RecommendationsPageMetaPage, UnsetType] = unset,
        view: Union[str, UnsetType] = unset,
        window: Union[CostRecommendationWindow, UnsetType] = unset,
        **kwargs,
    ):
        """
        Top-level JSON:API meta object for paginated cost recommendation responses.

        :param page: Pagination metadata for a page of cost recommendations.
        :type page: RecommendationsPageMetaPage, optional

        :param view: The status view applied to the recommendations.
        :type view: str, optional

        :param window: The time range read: the request's ``from`` and ``to`` resolved to the millisecond (a fractional
            time rounds up), or their defaults. The range includes the events with ``from`` <= timestamp < ``to``.
        :type window: CostRecommendationWindow, optional
        """
        if page is not unset:
            kwargs["page"] = page
        if view is not unset:
            kwargs["view"] = view
        if window is not unset:
            kwargs["window"] = window
        super().__init__(kwargs)
