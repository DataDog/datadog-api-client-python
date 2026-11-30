"""Import every module of the given roots, and resolve the imports their models make lazily."""

import importlib
import inspect
import pkgutil
import sys

from datadog_api_client_core.model_utils import OpenApiModel

LAZY_ATTRIBUTES = ("openapi_types", "additional_properties_type", "_composed_schemas")

for root in sys.argv[1:]:
    package = importlib.import_module(root)
    for info in pkgutil.walk_packages(package.__path__, f"{root}."):
        module = importlib.import_module(info.name)
        for _, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ == module.__name__ and issubclass(cls, OpenApiModel):
                for name in LAZY_ATTRIBUTES:
                    if name in vars(cls):
                        getattr(cls, name)
