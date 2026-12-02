from unittest.mock import Mock

from oci.auth.signers import SecurityTokenSigner
from oci.identity import IdentityClient
from oci.resource_search import ResourceSearchClient
from oci.usage_api import UsageapiClient
import pytest

from oci import __version__ as OCI_VERSION

from modules.oci_client import PORTAL_USER_AGENT, configure_client
from modules.version import __version__ as PORTAL_VERSION


@pytest.mark.parametrize('client_type', [IdentityClient, ResourceSearchClient, UsageapiClient])
def test_sdk_uses_exact_custom_user_agent(client_type):
    config = {'region': 'us-ashburn-1', 'additional_user_agent': 'existing-app/1.0'}
    client = client_type(config, signer=Mock(spec=SecurityTokenSigner))
    assert configure_client(client) is client
    assert client.base_client.user_agent == f'management-portal:{PORTAL_VERSION}:{OCI_VERSION}'
    assert client.base_client.user_agent == PORTAL_USER_AGENT
    assert config['additional_user_agent'] == 'existing-app/1.0'
