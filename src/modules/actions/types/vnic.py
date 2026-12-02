#!/usr/bin/python3.11
from oci.core.models import UpdateVnicDetails

from .base import ActionStrategy, BaseResourceType


class VnicResource(BaseResourceType):
    resource_type = 'Vnic'
    aliases = ('vnic',)
    extend_strategy = ActionStrategy.EXTEND_SDK_TAG
    extend_client_attr = 'virtual_network_client'
    extend_method_name = 'update_vnic'
    extend_identifier_param = 'vnic_id'
    extend_details_param = 'update_vnic_details'
    extend_details_cls = UpdateVnicDetails
