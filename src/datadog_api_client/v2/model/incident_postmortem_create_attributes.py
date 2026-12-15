# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations

from typing import List, Union, TYPE_CHECKING

from datadog_api_client.model_utils import (
    ModelNormal,
    cached_property,
    unset,
    UnsetType,
    UUID,
)


if TYPE_CHECKING:
    from datadog_api_client.v2.model.postmortem_cell import PostmortemCell


class IncidentPostmortemCreateAttributes(ModelNormal):
    @cached_property
    def openapi_types(_):
        from datadog_api_client.v2.model.postmortem_cell import PostmortemCell

        return {
            "cells": ([PostmortemCell],),
            "content": (str,),
            "document_url": (str,),
            "postmortem_template_id": (UUID,),
            "title": (str,),
        }

    attribute_map = {
        "cells": "cells",
        "content": "content",
        "document_url": "document_url",
        "postmortem_template_id": "postmortem_template_id",
        "title": "title",
    }

    def __init__(
        self_,
        cells: Union[List[PostmortemCell], UnsetType] = unset,
        content: Union[str, UnsetType] = unset,
        document_url: Union[str, UnsetType] = unset,
        postmortem_template_id: Union[UUID, UnsetType] = unset,
        title: Union[str, UnsetType] = unset,
        **kwargs,
    ):
        """
        Attributes for creating an incident postmortem. Send ``title`` and ``document_url`` to link
        an existing document, or ``postmortem_template_id`` to generate one from a template.

        :param cells: The postmortem cells, for templates stored in Datadog Notebooks.
        :type cells: [PostmortemCell], optional

        :param content: The postmortem content in Markdown, for templates stored in Confluence, Google Docs,
            or Notion.
        :type content: str, optional

        :param document_url: The URL of an existing postmortem document to link. Ignored when ``postmortem_template_id`` is set.
        :type document_url: str, optional

        :param postmortem_template_id: The ID of the postmortem template to generate the document from.
        :type postmortem_template_id: UUID, optional

        :param title: The title of the postmortem. Required with ``document_url``. Ignored for Datadog
            Notebooks templates, which name the notebook after the incident.
        :type title: str, optional
        """
        if cells is not unset:
            kwargs["cells"] = cells
        if content is not unset:
            kwargs["content"] = content
        if document_url is not unset:
            kwargs["document_url"] = document_url
        if postmortem_template_id is not unset:
            kwargs["postmortem_template_id"] = postmortem_template_id
        if title is not unset:
            kwargs["title"] = title
        super().__init__(kwargs)
