# Unless explicitly stated otherwise all files in this repository are licensed under the Apache-2.0 License.
# This product includes software developed at Datadog (https://www.datadoghq.com/).
# Copyright 2019-Present Datadog, Inc.
from __future__ import annotations


from datadog_api_client.model_utils import (
    ModelComposed,
    cached_property,
)


class FolderItemData(ModelComposed):
    def __init__(self, **kwargs):
        """
        A notebook or nested folder contained directly in a notebook folder.

        :param attributes: Public notebook metadata returned when listing or including direct folder contents.
        :type attributes: FolderNotebookAttributes

        :param id: The notebook ID.
        :type id: str

        :param type: The JSON:API resource type for notebooks.
        :type type: FolderNotebookType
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
        from datadog_api_client.v2.model.folder_notebook_data import FolderNotebookData
        from datadog_api_client.v2.model.folder_data import FolderData

        return {
            "oneOf": [
                FolderNotebookData,
                FolderData,
            ],
        }
