"""Shared OCI SDK request attribution."""
import platform

from typing import Protocol, TypeVar

from oci import __version__ as OCI_VERSION
from oci.base_client import BaseClient

from modules.version import __version__ as VERSION

PORTAL_USER_AGENT = (f"Oracle-PythonSDK/{OCI_VERSION} "
                     f"(python {platform.python_version()}; "
                     f"{platform.machine()}-{platform.system()}) "
                     f"Management-Portal/{VERSION}")

class OCIClient(Protocol):
    @property
    def base_client(self) -> BaseClient: ...


Client = TypeVar("Client", bound=OCIClient)


def configure_client(client: Client) -> Client:
    """Set the complete User-Agent used by the OCI SDK for outgoing requests."""
    client.base_client.user_agent = PORTAL_USER_AGENT
    return client
