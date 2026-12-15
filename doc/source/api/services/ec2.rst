

EC2 (ec2)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.ec2.AMI
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CustomerGateway
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DhcpOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2InstanceType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2VpcEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.FlowLog
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Instance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InternetGateway
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.KeyPair
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateVersion
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NatGateway
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkAcl
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterface
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PlacementGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RouteTable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Snapshot
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Subnet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Volume
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Vpc
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcPeeringConnection
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnConnection
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnGateway
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.ec2.AMIManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.CustomerGatewayManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.DhcpOptionsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.EC2InstanceTypeManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.EC2VpcEndpointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.FlowLogManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.InstanceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.InternetGatewayManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.KeyPairManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.LaunchTemplateManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.LaunchTemplateVersionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.NatGatewayManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.NetworkAclManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.NetworkInterfaceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.PlacementGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.RouteTableManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.SecurityGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.SnapshotManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.SubnetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.VolumeManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.VpcManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.VpcPeeringConnectionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.VpnConnectionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ec2.VpnGatewayManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.ec2.AdditionalKeyExchangeMethodsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AssociatedKmsKey
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttachmentEnaSrdSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttachmentEnaSrdUdpSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttributeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CapacityReservationSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CapacityReservationTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ConnectionTrackingSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CpuPerformanceFactor
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DefaultConnectionTrackingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DestinationOptionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DhcpConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DiskInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DnsEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2BaselinePerformanceFactors
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2BlockDeviceMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2BlockPublicAccessStates
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2CidrBlockAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2CloudWatchLogOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2ConnectionTrackingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2ConnectionTrackingSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2CpuOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2DetailedMonitoring
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2DnsOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2EbsInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2EbsOptimizedInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2EfaInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2EnaSrdUdpSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2EnclaveOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2FpgaInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2GpuInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2HibernationOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2IamInstanceProfile
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2IcmpTypeCode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2InferenceAcceleratorInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2InstanceStorageInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2InstanceTypeSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2LastError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2MediaAcceleratorInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2MemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2NetworkInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2NeuronInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2NitroTpmInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2Placement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2PlacementGroupInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2PrivateDnsNameOptionsOnLaunch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2ProcessorInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2ProvisionedBandwidth
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2PublicIpDnsNameOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2StateReason
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2VCpuInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2VolumePlacement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2VpcAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EbsBlockDevice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EbsCardInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EbsInstanceBlockDevice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ElasticGpuAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ElasticGpuSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ElasticInferenceAcceleratorAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnaSrdSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.FpgaDeviceInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.FpgaDeviceMemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.GpuDeviceInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.GpuDeviceMemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.GroupIdentifier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IKEVersionsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IgwFirewall
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ImageWatermark
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InferenceDeviceInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InferenceDeviceMemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceAcceleratorCount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceAcceleratorTotalMemoryMiB
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceAttachmentEnaSrdSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceAttachmentEnaSrdUdpSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceBaselineEbsBandwidthMbps
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceBlockDeviceMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceCreditSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceIpv4Prefix
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceIpv6Address
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceIpv6Prefix
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMaintenanceOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMemoryGiBPerVCpu
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMemoryMiB
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMetadataOptionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkBandwidthGbps
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkInterface
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkInterfaceAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkInterfaceAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkInterfaceCount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkPerformanceOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstancePrivateIpAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterface
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfaceAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfaceIpv6Address
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfacePrivateIpAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceTotalLocalStorageGB
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceTypeItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InternetGatewayAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IpPermission
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IpRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv4PrefixSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv4PrefixSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv6CidrBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv6PrefixSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv6PrefixSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv6Range
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateBlockDeviceMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateCapacityReservationSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateCpuOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEbsBlockDevice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateElasticInferenceAcceleratorResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEnaSrdSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEnaSrdUdpSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEnclaveOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateHibernationOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateIamInstanceProfileSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMaintenanceOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMarketOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMetadataOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceNetworkInterfaceSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceRequirements
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceSecondaryInterfaceSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateLicenseConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateNetworkPerformanceOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatePlacement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatePrivateDnsNameOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateSecondaryInterfaceIpv6Address
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateSpotMarketOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateTagSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatesMonitoring
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LicenseConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MediaDeviceInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MediaDeviceMemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MultiAvailabilityZoneVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NatGatewayAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NatGatewayAttachedAppliance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkAclAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkAclEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkAclPortRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkCardInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkFirewallAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfaceAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfaceAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfaceIpv6Address
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfacePrivateIpAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NeuronDeviceCoreInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NeuronDeviceInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NeuronDeviceMemoryInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.OperatorResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.OwnerOrganizationPath
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PayerResponsibilityEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PerformanceFactorReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1DHGroupNumbersListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1EncryptionAlgorithmsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1IntegrityAlgorithmsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2DHGroupNumbersListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2EncryptionAlgorithmsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2IntegrityAlgorithmsListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PrefixListId
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PrivateDnsNameOptionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PrivateIpAddressSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ProductCode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PropagatingVgw
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ResponseLaunchTemplateData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Route
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RouteTableAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RouteTableAssociationState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ScanResults
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecondaryInterfacePrivateIpAddressSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecurityGroupIdentifier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.StandbyVolumeAvailabilityZone
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SubnetCidrBlockState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SubnetIpPrefixes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SubnetIpv6CidrBlockAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.TagFieldSpecificationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.TagSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.TunnelOption
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.UserIdGroupPair
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VCpuCountRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VgwTelemetry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VolumeAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VolumePlacementResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcCidrBlockAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcCidrBlockState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcEncryptionControl
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcEncryptionControlExclusion
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcEncryptionControlExclusions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcIpv6CidrBlockAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcPeeringConnectionOptionsDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcPeeringConnectionStateReason
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpcPeeringConnectionVpcInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnAdditionalKeyExchange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnConnectionOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnStaticRoute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnTunnelLogOptions
    :show-inheritance:



Request/Response Models
-----------------------

Request/response models are models that are used to describe the structure of
the data that is sent to and received from the AWS service. They are used by
the managers to send requests to the service and to parse the responses that
are received.

You will not often use them directly -- typically they are used by the managers
internally to send requests and parse responses -- but they are included here
for completeness, and because occasionally we return them directly to you
because they have some useful additional information.



.. autopydantic_model:: botocraft.services.ec2.AcceleratorCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AcceleratorTotalMemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AcceptVpcPeeringConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AdditionalKeyExchangeMethodsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AssignPrivateIpAddressesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AssignedPrivateIpAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AssociateNatGatewayAddressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AssociateRouteTableResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttachNetworkInterfaceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttachVpnGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AttributeBooleanValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AuthorizeSecurityGroupEgressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AuthorizeSecurityGroupIngressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.AvailabilityZoneAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.BaselineEbsBandwidthMbpsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.BaselinePerformanceFactorsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CapacityReservationSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CloudWatchLogOptionsSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ConnectionTrackingSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CopyImageResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CopySnapshotResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CpuOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CpuPerformanceFactorRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateCustomerGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateDhcpOptionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateFlowLogsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateImageResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateInternetGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateLaunchTemplateResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateLaunchTemplateVersionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateNatGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateNetworkAclResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateNetworkInterfaceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreatePeeringConnectionOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreatePlacementGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateRouteResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateRouteTableResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateSecurityGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateVpcEndpointResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateVpcPeeringConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateVpnConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreateVpnGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.CreditSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteFlowLogsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteKeyPairResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteLaunchTemplateResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteLaunchTemplateVersionsResponseErrorItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteLaunchTemplateVersionsResponseSuccessItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteLaunchTemplateVersionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteNatGatewayResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteSecurityGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteSnapshotReturnCode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteVpcEndpointsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeleteVpcPeeringConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DeregisterImageResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeCustomerGatewaysResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeDhcpOptionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeFlowLogsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeImagesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeInstanceTypesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeInstancesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeInternetGatewaysResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeKeyPairsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeLaunchTemplateVersionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeLaunchTemplatesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeLockedSnapshotsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeNatGatewaysResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeNetworkAclsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeNetworkInterfacePermissionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeNetworkInterfacesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribePlacementGroupsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeRouteTablesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeSecurityGroupsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeSnapshotsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeSubnetsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVolumesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpcAttributeResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpcEndpointsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpcPeeringConnectionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpcsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpnConnectionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DescribeVpnGatewaysResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DestinationOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DisableImageDeregistrationProtectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DisableSnapshotBlockPublicAccessResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DisassociateNatGatewayAddressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.DnsOptionsSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2CapacityReservationTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2LaunchTemplateSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2MemoryGiBPerVCpuRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2NetworkBandwidthGbpsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2ResponseError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EC2VolumeModification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EbsInstanceBlockDeviceSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ElasticGpuSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ElasticInferenceAccelerator
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnaSrdSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnaSrdUdpSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnableImageDeregistrationProtectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnableSnapshotBlockPublicAccessResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.EnclaveOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.GetSnapshotBlockPublicAccessStateResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.HibernationOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IKEVersionsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.IamInstanceProfileSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ImportKeyPairResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceBlockDeviceMappingSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceIpv6AddressRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMaintenanceOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMarketOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceMetadataOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkInterfaceSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceNetworkPerformanceOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceRequirementsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfaceIpv6AddressRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfacePrivateIpAddressRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceSecondaryInterfaceSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.InstanceStateChange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv4PrefixSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Ipv6PrefixSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.KeyPairInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateBlockDeviceMappingRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateCapacityReservationSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateCpuOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEbsBlockDeviceRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateElasticInferenceAccelerator
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateEnclaveOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateHibernationOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateIamInstanceProfileSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMaintenanceOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMarketOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceMetadataOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceNetworkInterfaceSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateLicenseConfigurationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateNetworkPerformanceOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatePlacementRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatePrivateDnsNameOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateSecondaryInterfaceIpv6AddressRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateSpotMarketOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplateTagSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LaunchTemplatesMonitoringRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LicenseConfigurationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LockSnapshotResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.LockedSnapshotsInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ModifyVolumeResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ModifyVpcEndpointResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ModifyVpcPeeringConnectionOptionsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ModifyVpnConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MultiAvailabilityZoneVolumeConfigurationModifyRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.MultiAvailabilityZoneVolumeConfigurationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfaceAttachmentChanges
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfaceCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfacePermission
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NetworkInterfacePermissionState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.NewDhcpConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.OperatorRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PeeringConnectionOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PeeringConnectionOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PerformanceFactorReferenceRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1DHGroupNumbersRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1EncryptionAlgorithmsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase1IntegrityAlgorithmsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2DHGroupNumbersRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2EncryptionAlgorithmsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Phase2IntegrityAlgorithmsRequestListValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.PrivateDnsNameOptionsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ReferencedSecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RejectVpcPeeringConnectionResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RequestLaunchTemplateData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.Reservation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RevokeSecurityGroupEgressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RevokeSecurityGroupIngressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RevokedSecurityGroupRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.RunInstancesMonitoringEnabled
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecondaryInterfacePrivateIpAddressSpecificationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecureBlobAttributeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SecurityGroupRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SpotMarketOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.StandbyVolumeAvailabilityZoneRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.StartInstancesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.StopInstancesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.SubnetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.TerminateInstancesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.TotalLocalStorageGBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.UnlockSnapshotResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.UnsuccessfulItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.UnsuccessfulItemError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VCpuCountRangeRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ValidationError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.ValidationWarning
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnAdditionalKeyExchangeRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnConnectionOptionsSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnTunnelLogOptionsSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ec2.VpnTunnelOptionsSpecification
    :show-inheritance:


