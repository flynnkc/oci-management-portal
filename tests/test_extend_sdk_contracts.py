"""Validate declarative extend mappings against the installed OCI SDK."""
import ast
import inspect

import pytest

from modules.actions import client_bundle
from modules.actions.extend.extend import Extender
from modules.actions.types import ActionStrategy, BaseResourceType


def sdk_client_classes():
    # Resolve the real bundle's constructors without creating authenticated clients.
    tree = ast.parse(inspect.getsource(client_bundle.ClientBundle))
    return {
        node.targets[0].attr: getattr(client_bundle, node.value.func.id)
        for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Attribute)
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Name)
        and node.value.func.id.endswith("Client")
    }


RESOURCE_TYPES = [
    cls
    for cls in Extender._resource_registry().resource_types()
    if cls.extend_strategy == ActionStrategy.EXTEND_SDK_TAG
    and cls.extend is BaseResourceType.extend
    and cls.extend_sdk_tag is BaseResourceType.extend_sdk_tag
]
CLIENT_CLASSES = sdk_client_classes()


@pytest.mark.parametrize("resource_cls", RESOURCE_TYPES, ids=lambda cls: cls.resource_type)
def test_declarative_extend_matches_sdk_contract(resource_cls):
    client_cls = CLIENT_CLASSES[resource_cls.extend_client_attr]
    method = getattr(client_cls, resource_cls.extend_method_name)
    tags = {"lifecycle": {"expires_on": "2027-01-01"}}
    details = resource_cls.extend_details_cls(defined_tags=tags)

    inspect.signature(method).bind(
        None,
        **{
            resource_cls.extend_identifier_param: "resource-id",
            resource_cls.extend_details_param: details,
        },
    )
    assert "defined_tags" in details.attribute_map
    assert details.defined_tags == tags
