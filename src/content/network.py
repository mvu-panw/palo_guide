D = "https://docs.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "ngfw-hardware", "cat": "network-security",
        "name": "Hardware NGFWs (PA-Series)",
        "tagline": "Physical next-generation firewalls running PAN-OS, from rugged branch boxes to data center platforms.",
        "chips": ["PAN-OS", "Single-pass architecture", "Precision AI"],
        "summary": """<p>The PA-Series firewalls are the physical form of the Palo Alto Networks next-generation firewall (NGFW).
They all run the same operating system, <strong>PAN-OS</strong>, so policy and features look the same whether the box sits in a
substation, a branch, or a data center core. PAN-OS classifies traffic by application (App-ID), user (User-ID), device (Device-ID)
and content (Content-ID), not just by port and IP address, and it does this in a <em>single pass</em>: each packet is
parsed once, and all the security functions run against that one parse.</p>
<p>On their own, the firewalls do stateful application-aware filtering, NAT, VPN, routing and decryption. Most of the threat
prevention comes from the <a href="advanced-threat-prevention.html">cloud-delivered security services</a> (CDSS) you subscribe to.</p>""",
        "capabilities": [
            "App-ID, User-ID, Device-ID and Content-ID classification in one single-pass engine.",
            "SSL/TLS decryption and inspection; the PA-5500 Series is post-quantum-cryptography ready.",
            "Site-to-site IPsec VPN and GlobalProtect remote access (gateways and portals).",
            "Optional CDSS subscriptions: Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security, Device Security, Enterprise DLP, SaaS Security, AI Access Security.",
            "High availability (active/passive, active/active) and, on the largest models, NGFW clustering.",
        ],
        "analogy": """<p>A hardware NGFW is a <strong>customs checkpoint</strong> at the border of a network. An old firewall is a gate guard who
only checks the address on the envelope. A next-generation firewall opens the package, asks who sent it and what application it
belongs to, and checks it against a watch list. It does all of that in one pass through the X-ray machine, not five separate inspections.</p>
<p class="map">Checkpoint = firewall · inspection lanes = throughput · watch-list subscriptions = CDSS · head office = Panorama / Strata Cloud Manager.</p>""",
        "sizing_table": {
            "head": ["Series", "Models", "Firewall (appmix)", "Threat Prevention", "IPsec VPN", "Max sessions", "Typical fit"],
            "rows": [
                ["PA-400R", "410R, 450R, 455R (some with 5G)", "1.4–3.2 Gbps", "0.65–1.8 Gbps", "0.65–1.3 Gbps", "64K–200K", "Ruggedized: utilities, OT, harsh sites"],
                ["PA-1400", "1410, 1420", "8.5–9.5 Gbps", "4.5–6.2 Gbps", "4.1–5.6 Gbps", "945K–1.4M", "Branch and mid-size campus"],
                ["PA-3400", "3410, 3420, 3430, 3440", "14–35 Gbps", "7.5–20 Gbps", "6.6–14.5 Gbps", "1.4M–3M", "Internet edge, large branch, campus"],
                ["PA-5400", "5410, 5420, 5430, 5440, 5445", "52–90 Gbps", "35–76 Gbps", "20–64 Gbps", "5M–48M", "Data center and service provider edge"],
                ["PA-5500", "5540, 5550, 5560, 5570, 5580", "150–375 Gbps", "90–300 Gbps", "80–170 Gbps", "39M–99M", "Hyperscale data center; PQC-ready; clustering"],
            ],
            "caption": "Ranges from the current series datasheets. Firewall throughput is App-ID with logging on (appmix). "
                       "Threat Prevention throughput adds IPS, antivirus, anti-spyware, WildFire, file blocking and logging. "
                       "Other families (the PA-400 desktop series and the PA-7500 chassis) have their own datasheets.",
        },
        "design": [
            "<strong>Size on Threat Prevention throughput, not firewall throughput.</strong> Customers turn the security profiles on, so the threat number is the realistic ceiling. Then factor in how much traffic will be decrypted, because decryption costs extra capacity.",
            "Check <strong>max sessions</strong> and <strong>new sessions per second</strong> for data center and service-provider designs. Connection rate, not bandwidth, is often the limit.",
            "Pick the interface mix (1/10/25/40/100/400G, copper vs. fiber) and the power and redundancy needs, not just the throughput.",
            "<strong>High availability:</strong> active/passive is the default design; active/active suits asymmetric routing. <strong>NGFW clustering</strong> (PA-7500 from PAN-OS 11.1.3, and PA-5540 to PA-5580 from PAN-OS 12.1.2) joins two firewalls over one High Speed Chassis Interconnect link with sub-second failover. The pair's capacity is one node, not two.",
            "Need more <strong>virtual systems</strong> (VSYS) than the base quantity? That's a separately purchased license.",
            "Plan logging and management at the same time: <a href=\"panorama.html\">Panorama</a> or <a href=\"strata-cloud-manager.html\">Strata Cloud Manager</a>, plus log storage (<a href=\"strata-logging-service.html\">Strata Logging Service</a> or Panorama Log Collectors).",
        ],
        "license_model": "Buy the appliance, then add a support contract and per-firewall security subscriptions (sold individually or bundled).",
        "licensing": [
            "<strong>Hardware plus support.</strong> A valid support license is required to download PAN-OS updates.",
            "<strong>Security subscriptions are per firewall:</strong> Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security, Device Security, Enterprise DLP, SaaS Security Inline, AI Access Security, GlobalProtect, Advanced SD-WAN. Each one is activated with an auth code on the firewall or through the Customer Support Portal.",
            "<strong>Precision AI Pro Bundle:</strong> one SKU combining Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security, Advanced SD-WAN and Device Security. It costs less than buying them separately.",
            "The firewall needs a <strong>device certificate</strong> to reach the cloud services. After activating WildFire, URL Filtering or DNS Security, commit to start enforcement.",
            "Management is licensed separately: a Panorama device-management license or Strata Cloud Manager (Essentials is free; Pro is paid).",
            "Large enterprises can add some services through an <strong>Enterprise License Agreement (ELA)</strong>, which assigns subscriptions in bulk.",
            "<strong>Expiry:</strong> the system log warns daily from 30 days before a subscription expires. A license ends at 00:00 GMT on the day after its end date; what keeps working afterwards depends on the subscription.",
            "<strong>Prisma Agent for NGFW</strong> replaces the GlobalProtect gateway license (per-platform SKUs, HA-pair SKUs, ELA or Software NGFW credits); see <a href=\"globalprotect.html\">GlobalProtect</a>.",
            "<strong>Quantum-Safe Security</strong> is a Strata Cloud Manager app licensed by the number of NGFWs you associate. Activation provisions the service, Strata Logging Service and an optional Cloud Identity Engine, on an existing SCM Essentials or Pro tenant (or a new Essentials one). Extra licenses activated on the same tenant pool together.",
        ],
        "related": ["advanced-threat-prevention", "panorama", "strata-cloud-manager", "vm-series", "globalprotect"],
        "sources": [
            ("PA-400R, PA-1400, PA-3400, PA-5400 and PA-5500 Series datasheets", None),
            ("Precision AI Pro Bundle datasheet", None),
            ("Activate Subscription Licenses", D + "ngfw/getting-started/ngfw-compatible-subscriptions/activate-subscription-licenses"),
            ("NGFW Clustering", D + "ngfw/administration/ngfw-clustering"),
            ("Enterprise License Agreement Add-on Activation", D + "common-services/subscription-and-tenant-management/enterprise-license-agreement-add-on-activation"),
            ("What Happens When Licenses Expire?", D + "ngfw/getting-started/ngfw-compatible-subscriptions/what-happens-when-licenses-expire"),
            ("Activate a Quantum-Safe Security License", D + "network-security/quantum-security/administration/quantum-safe-security/activate-a-quantum-safe-security-license"),
        ],
    },
    {
        "slug": "vm-series", "cat": "network-security",
        "name": "VM-Series",
        "tagline": "The NGFW as a virtual machine for private clouds, hypervisors and public clouds.",
        "chips": ["Virtual NGFW", "Software NGFW credits"],
        "summary": """<p>The VM-Series is PAN-OS packaged as a virtual machine. It brings the same App-ID, threat prevention and decryption
as the hardware firewalls to places where there is no rack to put a box in: VMware ESXi and NSX, KVM, Hyper-V, Cisco ACI,
and the public clouds (AWS, Azure, Google Cloud, Oracle Cloud and Alibaba Cloud).</p>
<p>It is the right choice when the customer wants to <em>run and control</em> the firewall instances themselves, such as for
east-west segmentation in a private data center, an inspection hub in a cloud transit network, or a custom autoscaling design.</p>""",
        "capabilities": [
            "Full PAN-OS feature set, managed by Panorama or Strata Cloud Manager.",
            "Deployable on all major hypervisors and public clouds, with autoscaling templates.",
            "Same CDSS subscriptions as hardware, funded from the same credit pool.",
        ],
        "analogy": """<p>If the hardware firewall is a customs building, the VM-Series is a <strong>portable customs office you set up inside someone
else's building</strong>, such as a cloud provider's data center. Same officers, same rulebook, but you rent the floor space and
choose how many desks (vCPUs) to staff.</p>""",
        "design": [
            "<strong>Size by vCPU.</strong> Performance scales with the vCPUs and memory you give the VM. Use the VM-Series performance and capacity data for the target cloud or hypervisor, with the security services you plan to enable.",
            "<strong>Public cloud patterns:</strong> a centralized inspection hub (transit VPC/VNet behind a cloud load balancer), distributed firewalls per VPC, or autoscaling groups. The cloud's networking constructs drive the design more than the firewall does.",
            "<strong>Private cloud:</strong> place VM-Series firewalls for east-west segmentation between application tiers (for example, VMware NSX service insertion).",
            "Decide early who manages it (Panorama or Strata Cloud Manager) and where logs go, because a deployment profile can include a Panorama.",
            "Would the customer rather not manage instances at all? Compare <a href=\"cloud-ngfw.html\">Cloud NGFW</a>, which is a managed service.",
        ],
        "license_model": "Software NGFW credits: a prepaid pool of credits spent on vCPUs and security services through deployment profiles. Fixed-model licenses and cloud marketplace pay-as-you-go are also available.",
        "license_table": {
            "head": ["Option", "How it works", "Changes"],
            "rows": [
                ["Software NGFW credits, flexible vCPU (the usual choice)", "Buy a credit pool. Create a <em>deployment profile</em> that names the vCPUs per firewall, the number of firewalls and the subscriptions. All firewalls in the profile share one auth code.", "Edit the profile; connected firewalls pick up changes without a reboot."],
                ["Software NGFW credits, fixed vCPU", "Credits are consumed according to a VM-Series model size.", "Changing the model can require a reboot."],
                ["VM-Series model license (fixed)", "Legacy per-model licenses, activated per firewall.", "Changing model means a license change and a reboot."],
                ["Cloud marketplace (PAYG / BYOL)", "Hourly billing through the cloud provider's marketplace, or bring your own license.", "Follows the marketplace's terms."],
            ],
        },
        "licensing": [
            "Credits are managed in the Customer Support Portal; only a user with the <strong>Credit Administrator</strong> role can activate and manage them.",
            "The same credit pool can fund CDSS subscriptions, Device Security, Strata Cloud Manager for VM-Series, and other software firewalls such as CN-Series and Prisma AIRS.",
            "A deployment profile can include a Panorama for management or as a dedicated Log Collector.",
        ],
        "related": ["cn-series", "cloud-ngfw", "ngfw-hardware", "prisma-airs"],
        "sources": [
            ("Software NGFW Credits Activation", D + "common-services/subscription-and-tenant-management/software-ngfw-credits-activation"),
            ("Register the VM-Series Firewall (Software NGFW Credits)", D + "vm-series/activation-and-onboarding/software-ngfw/register-the-vm-series-firewall-software-ngfw-credits"),
            ("VM-Series Deployment Guide: Flexible vCPUs and Fixed Model Deployment", None),
        ],
    },
    {
        "slug": "cn-series", "cat": "network-security",
        "name": "CN-Series",
        "tagline": "The NGFW as containers, for Layer 7 security inside Kubernetes clusters.",
        "chips": ["Kubernetes", "Credits per vCPU"],
        "summary": """<p>CN-Series is the containerized form of the NGFW. It runs as pods inside a Kubernetes cluster and inspects traffic
between containers in the same cluster, and between containers and other workloads (VMs, bare-metal servers). It gives
platform teams App-ID and threat prevention for east-west container traffic, which cloud-native network policies can't do.</p>
<p>Panorama manages it through the Kubernetes plugin. Standard Kubernetes tools (kubectl, Helm) deploy it; Panorama does not orchestrate the cluster.</p>""",
        "capabilities": [
            "Deployment modes: Kubernetes Service (recommended), DaemonSet, Kubernetes CNF, and CNF L3 standalone (also used for 5G).",
            "Supports managed Kubernetes (EKS, AKS, GKE, ACK) and OpenShift.",
            "Same threat prevention and URL filtering subscriptions as other NGFWs.",
        ],
        "analogy": """<p>Kubernetes is a busy <strong>apartment building</strong> where tenants (containers) constantly move in and out. CN-Series is a
<strong>security desk on every floor</strong> (DaemonSet), or a shared security office that scales its staff up and down as needed
(Kubernetes Service). Either way, it checks what is passing between apartments, not just what comes through the front door.</p>""",
        "design": [
            "<strong>Kubernetes Service mode</strong> (recommended): the firewall data-plane pods scale independently of the nodes, which uses fewer vCPUs in large clusters.",
            "<strong>DaemonSet mode:</strong> one firewall pod per node. Simple, but every node costs firewall vCPUs.",
            "Size by the vCPUs you give the CN-NGFW pods, because that's what's licensed.",
            "Panorama (with the Kubernetes plugin) is required. A deployment profile can provision a virtual Panorama.",
            "For AI workloads in Kubernetes, there's a documented migration path from CN-Series to <a href=\"prisma-airs.html\">Prisma AIRS</a> network intercept.",
        ],
        "license_model": "Software NGFW credits: one token for each vCPU used by CN-NGFW pods, assigned through a deployment profile.",
        "licensing": [
            "Activate credits, then create a CN-Series <strong>deployment profile</strong> in the Customer Support Portal. It sets the vCPUs and generates one auth code for the cluster.",
            "Licenses apply at the <strong>cluster level</strong>. An individual pod may appear unlicensed, but all pods stay licensed until the whole cluster is delicensed.",
            "<strong>Over-allocation grace period:</strong> 30 days in Kubernetes Service mode (after that, every CN-Series firewall in the cluster is delicensed); 4 hours in DaemonSet mode (after that, unlicensed pods stop passing traffic).",
            "Subscriptions can be added to or removed from the deployment profile after creation.",
        ],
        "related": ["vm-series", "panorama", "prisma-airs", "cortex-cloud"],
        "sources": [
            ("License the CN-Series Firewall", D + "cn-series/activation-and-onboarding/license-the-cn-series-firewall"),
            ("Deployment Modes of CN-Series Firewalls", D + "cn-series/deployment/cn-deployment/deployment-modes-of-cn-series-firewalls"),
        ],
    },
    {
        "slug": "cloud-ngfw", "cat": "network-security",
        "name": "Cloud NGFW for AWS and Azure",
        "tagline": "The NGFW as a managed cloud service: no instances to patch, scale or keep highly available.",
        "chips": ["Managed service", "Marketplace PAYG", "Credits"],
        "summary": """<p>Cloud NGFW is a managed firewall service sold through the AWS and Azure marketplaces. You create an NGFW resource and
attach it to your cloud network. Palo Alto Networks runs, scales, patches and keeps the firewall highly available. You still
get App-ID, threat prevention and URL filtering, managed through the Cloud NGFW console, Panorama, or Strata Cloud Manager.</p>""",
        "capabilities": [
            "Built-in high availability and autoscaling run by Palo Alto Networks.",
            "Security add-ons: Threat Prevention, Advanced URL Filtering, Advanced DNS Security, Advanced WildFire.",
            "Optional central management by Panorama or Strata Cloud Manager, with logs in Strata Logging Service.",
            "Networking add-ons such as Egress NAT (on AWS it can replace AWS NAT gateway charges).",
        ],
        "analogy": """<p>VM-Series is buying a car and maintaining it yourself. Cloud NGFW is <strong>a ride-hailing service</strong>: you say where
you need protection and pay by the hour and by the distance (gigabytes). Someone else handles the oil changes, spare tires and
extra cars at rush hour.</p>""",
        "design": [
            "Choose it when the customer is cloud-first and wants the firewall to behave like a native cloud service. Choose VM-Series when they need full control of instances, custom routing, or a feature only VM-Series has.",
            "Deploy either centrally (one inspection point for many VPCs/VNets) or distributed (per VPC/VNet). The cloud's networking design drives the choice.",
            "Estimate cost with the official AWS and Azure <strong>pricing estimators</strong>. Cost is driven by resource-hours, gigabytes processed, and which add-ons are on.",
            "Logging to Strata Logging Service scales automatically with Cloud NGFW on AWS; there's no storage to size.",
        ],
        "license_model": "Pay-as-you-go through the AWS or Azure marketplace (resource-hours plus per-GB traffic, plus add-ons), or prepaid Software NGFW credits with PAYG for overage.",
        "licensing": [
            "<strong>PAYG:</strong> an hourly rate per NGFW resource plus a per-GB rate for traffic processed. Each security add-on and the central-management add-on are also metered by hour and traffic, with tiered traffic pricing based on the month's total.",
            "<strong>Credits:</strong> prepay a 1–3 year contract on AWS (1–5 years on Azure, also available at a private price through Palo Alto Networks or partners). Monthly usage above the credits is billed at PAYG rates, and the tenant reverts to PAYG when credits expire.",
            "Marketplace benefits apply: consolidated billing, AWS EDP, and Azure MACC commitment drawdown.",
            "Managing Cloud NGFW from Panorama does <strong>not</strong> consume Panorama device licenses, and logs go to Strata Logging Service with no extra storage charge.",
            "<strong>Cloud NGFW for AWS change:</strong> from September 1, 2026, standard DNS Security and WildFire can't be bought for new deployments. Advanced WildFire and Advanced DNS Security are billed as integrated add-ons at 30% of the base firewall credits.",
            "Advanced URL Filtering capabilities are included with Cloud NGFW for AWS; on Azure it's a subscription.",
        ],
        "related": ["vm-series", "strata-cloud-manager", "panorama", "advanced-wildfire"],
        "sources": [
            ("Cloud NGFW for AWS Pricing", D + "cloud-ngfw-aws/reference/pricing"),
            ("Cloud NGFW for Azure Pricing", D + "cloud-ngfw-azure/reference/cloud-ngfw-for-azure-pricing"),
            ("Cloud NGFW Procurement and Management with Software NGFW Credits", D + "cloud-ngfw-aws/reference/credit-distribution/cloud-ngfw-procurement-and-management-with-software-ngfw-credits"),
            ("Activate Advanced URL Filtering License", D + "advanced-url-filtering/administration/configuring-url-filtering/activate-url-filtering-license"),
        ],
    },
    {
        "slug": "panorama", "cat": "network-security",
        "name": "Panorama",
        "tagline": "Centralized management and log collection for fleets of firewalls, on premises or in your own cloud.",
        "chips": ["On-prem / self-hosted", "Device-management license"],
        "summary": """<p>Panorama is the long-standing central manager for Palo Alto Networks firewalls. It pushes shared policy and
configuration to many firewalls using <strong>device groups</strong> (policy and objects) and <strong>templates</strong>
(network and device settings), and it collects and reports on their logs.</p>
<p>It runs as a virtual appliance (on ESXi, KVM, Hyper-V and the major public clouds) or on dedicated <strong>M-Series</strong> hardware.
It also manages CN-Series and can manage Prisma Access through its Cloud Services plugin.</p>""",
        "capabilities": [
            "Device groups and templates for consistent policy across many firewalls.",
            "Three modes: Panorama (management plus local logging), Management Only, and Log Collector.",
            "Aggregated logging, the Application Command Center (ACC), and reports across the fleet.",
            "Plugins for Kubernetes (CN-Series), cloud services (Prisma Access) and more.",
        ],
        "analogy": """<p>Panorama is the <strong>head office of a retail chain</strong>. It writes the store policies once and sends them to every
branch, and every branch sends its receipts (logs) back. Dedicated Log Collectors are the <strong>regional warehouses</strong>
that store the receipts when one head office can't hold them all.</p>""",
        "sizing_table": {
            "head": ["Platform", "Firewalls managed (license sizes)", "Logging notes"],
            "rows": [
                ["Panorama virtual appliance", "25, 100 or 1,000; up to 2,500 in Management Only mode on a properly resourced VM", "Panorama mode: 1–12 virtual logging disks of 2 TB (24 TB per appliance, 48 TB per HA pair)"],
                ["M-200 / M-300 / M-500", "25, 100 or 1,000", "RAID log storage; for high log rates and long retention"],
                ["M-600 / M-700", "Up to 5,000 in Management Only mode", "The largest deployments; 10 Gbps interfaces on M-500/M-600"],
            ],
            "caption": "Use M-Series or Dedicated Log Collectors when log rates exceed roughly 10,000 logs per second or retention needs are long.",
        },
        "design": [
            "Size on two separate axes: <strong>how many firewalls</strong> (sets the device-management license) and <strong>how many logs per second, kept for how long</strong> (sets the log storage and Log Collectors).",
            "For large fleets, run Panorama in Management Only mode and add Dedicated Log Collectors in Collector Groups close to the firewalls.",
            "Deploy Panorama as a high-availability pair. Log Collector redundancy is configured separately in the Collector Group.",
            "As an alternative to on-prem logging, send logs to <a href=\"strata-logging-service.html\">Strata Logging Service</a>.",
            "Planning a move to cloud management? <a href=\"strata-cloud-manager.html\">Strata Cloud Manager</a> can also give Panorama-managed firewalls AI-powered operations.",
            "The legacy Panorama mode on the virtual appliance has been unsupported since September 1, 2025.",
        ],
        "license_model": "A device-management license sized by number of firewalls (25, 100 or 1,000, then 1,000-firewall increments up to 5,000 on M-600, M-700 or ESXi, or 2,500 on other virtual appliances), plus support. M-Series hardware is bought separately.",
        "licensing": [
            "The <strong>device-management license</strong> sets how many firewalls Panorama can manage; activate it under <em>Panorama &gt; Licenses</em>.",
            "Panorama needs a <strong>valid support license</strong>, and so does every managed firewall.",
            "<strong>Software NGFW credits</strong> can fund a Panorama in a VM-Series or CN-Series deployment profile, and existing Panorama devices can migrate to the Software NGFW license while keeping their serial number.",
            "Cloud NGFW resources managed by Panorama don't count against the device-management license.",
            "Some services need a plugin plus a license tied to the Panorama serial number, such as Prisma Access (Cloud Services plugin) and Enterprise DLP.",
            "<strong>Beyond 1,000 firewalls:</strong> add 1K device-management licenses (PAN-M-600-P-1K, PAN-M-700-P-1K, or PAN-PRA-1000 for the virtual appliance). An M-600, M-700 or ESXi virtual appliance manages up to 5,000 firewalls; other virtual appliance platforms up to 2,500.",
            "If Panorama's <strong>support</strong> license lapses it still manages firewalls and collects logs, but software and content updates stop, and Panorama must stay at or above the firewalls' versions.",
        ],
        "related": ["strata-cloud-manager", "strata-logging-service", "ngfw-hardware", "cn-series"],
        "sources": [
            ("Panorama Models", D + "panorama/getting-started/panorama-overview/panorama-models"),
            ("Determine Panorama Log Storage Requirements", D + "panorama/getting-started/plan-your-panorama-deployment/determine-panorama-log-storage-requirements"),
            ("Cloud NGFW for AWS Pricing (Panorama license note)", D + "cloud-ngfw-aws/reference/pricing"),
            ("Increased Device Management Capacity for M-Series and Panorama Virtual Appliance", D + "panorama/getting-started/set-up-panorama/manage-large-scale-firewall-deployments/increased-device-management-capacity-for-m-series-panorama-virtual-appliance"),
            ("What Happens When Licenses Expire?", D + "ngfw/getting-started/ngfw-compatible-subscriptions/what-happens-when-licenses-expire"),
        ],
    },
    {
        "slug": "strata-cloud-manager", "cat": "network-security",
        "name": "Strata Cloud Manager",
        "tagline": "Cloud-delivered, AI-powered management and operations for NGFWs and Prisma Access in one console.",
        "chips": ["SaaS management", "Essentials free / Pro paid"],
        "summary": """<p>Strata Cloud Manager (SCM) is the cloud-delivered management and operations console for the network security
portfolio. One interface configures and monitors NGFWs (every model and form factor) and Prisma Access. It pulls in telemetry from
every enforcement point, and it includes AIOps (health, best practices, upgrade planning), ADEM (digital experience monitoring)
and an AI copilot.</p>
<p>It succeeds the separate AIOps for NGFW, ADEM and Strata Logging Service products. Customers with those licenses are
migrated to SCM licenses automatically.</p>""",
        "capabilities": [
            "Configuration and policy management for NGFW and SASE, with Command Center dashboards and Activity Insights.",
            "Best Practices reporting, plus (Pro) real-time inline best-practice checks as you configure.",
            "Health insights and alerts; Pro adds forecasting, anomaly detection, root-cause analysis and Capacity Analyzer.",
            "Pro: AI-powered policy analysis, Software Upgrade Planner, ADEM, and Strata Logging Service with 1-year retention.",
            "Extensions such as Next-Generation Trust Security (certificate lifecycle) run inside SCM.",
        ],
        "analogy": """<p>Panorama is a head office you build and run yourself. Strata Cloud Manager is <strong>head office as a service, with a
built-in operations analyst</strong>: someone who notices a store's freezer is about to fail (health forecasting), points out
policies that break best practice, and tells you which software version each branch should upgrade to.</p>""",
        "design": [
            "SCM works per tenant (tenant service group). Choose the <strong>region</strong> for logs and data at activation.",
            "It can manage firewalls directly, or give AIOps visibility to firewalls that are still managed by Panorama, so the move from Panorama can be gradual.",
            "Prisma Access managed by SCM <em>requires</em> SCM (Essentials at minimum) and Strata Logging Service.",
            "Some features (Command Center visibility, many analytics) need firewall logs in Strata Logging Service. That's included with Pro and a paid add-on with Essentials.",
        ],
        "license_model": "Essentials is free with NGFW and Prisma Access; Pro is a paid upgrade that adds AIOps, ADEM and Strata Logging Service with 1-year retention.",
        "license_table": {
            "head": ["", "Essentials", "Pro"],
            "rows": [
                ["Price", "Free with NGFW, VM-Series (credits) and Prisma Access", "Paid upgrade (NGFW, VM-Series, Prisma Access, Cloud NGFW)"],
                ["Config and policy management, Command Center, best-practice reports, basic health alerts", "Included", "Included"],
                ["Strata Logging Service", "Optional paid add-on", "Included: unlimited storage, 1-year retention"],
                ["ADEM, AI policy analysis, inline best practices, predictive health, Upgrade Planner", "—", "Included"],
            ],
        },
        "licensing": [
            "AIOps for NGFW Premium, AI-Powered ADEM and Strata Logging Service with sized storage reached end-of-sale on May 8, 2025. Existing customers migrate automatically, at no cost, with the same terms.",
            "Activating Device Security automatically creates an SCM Essentials instance if the tenant doesn't have one.",
            "VM-Series funded by Software NGFW credits can be licensed for SCM through the credit pool.",
            "Essentials and Pro can't yet be activated in support accounts that already hold sized-storage Strata Logging Service, AIOps for NGFW or Prisma Access; those keep their existing licenses.",
            "Buying a Prisma Agent or ELA SKU also gives you SCM Essentials, and the Quantum-Safe Security app deploys SCM Essentials if the tenant has none.",
        ],
        "related": ["panorama", "strata-logging-service", "adem", "next-gen-trust-security", "prisma-access"],
        "sources": [
            ("Strata Cloud Manager Licenses", D + "strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support"),
            ("Strata Cloud Manager datasheet", None),
            ("Your Prisma Agent License for NGFW Deployments", D + "prisma-agent/administration/license-and-activation/ngfw-support-for-prisma-agent/your-prisma-agent-license-for-ngfw-deployments"),
        ],
    },
    {
        "slug": "strata-logging-service", "cat": "network-security",
        "name": "Strata Logging Service",
        "tagline": "Cloud log storage that most Strata analytics, AIOps and Prisma Access features depend on.",
        "chips": ["Cloud logging", "1-year retention"],
        "summary": """<p>Strata Logging Service (formerly Cortex Data Lake for firewall logs) stores logs from NGFWs, Prisma Access and other
Strata products in the cloud. It can also forward them to a SIEM or other destinations. Many features depend on it, including
Strata Cloud Manager dashboards, AIOps, SaaS Security Inline and Device Security analytics, and Prisma Access is <em>required</em>
to have it.</p>""",
        "capabilities": [
            "Ingests, stores and forwards logs from every firewall form factor and from Prisma Access.",
            "Regional storage you choose at activation.",
            "Log forwarding to syslog, HTTPS or SIEM destinations.",
        ],
        "analogy": """<p>Strata Logging Service is the <strong>flight recorder in the cloud</strong> for the network security fleet. Every firewall's
black box streams to one recorder, which is where investigators, dashboards and AI analysis go to replay what happened.</p>""",
        "design": [
            "Under the current license (since October 2024), storage is unlimited and retention is one year, so there's usually no storage to size.",
            "Legacy sized-storage sizing used the log rate, an average large-log size of about 5,000 bytes (traffic, threat, URL), Prisma Access users and throughput, and the retention target. The SLS Estimator did the math.",
            "Pick the region to meet data-residency needs, because it can't easily move later.",
        ],
        "license_model": "Included in Strata Cloud Manager Pro (unlimited storage, 1-year retention); otherwise a standalone license or an add-on to SCM Essentials.",
        "licensing": [
            "Get it by buying a Strata Logging Service license or Strata Cloud Manager Pro, which includes it.",
            "Customers with pre-October 2024 sized-storage licenses migrate automatically (from March 2025) to the new model: unlimited storage and one-year retention, with a 7-day notice.",
            "Prisma Access requires a Strata Logging Service license. Some Device Security subscriptions require one and others don't.",
        ],
        "related": ["strata-cloud-manager", "panorama", "prisma-access", "device-security"],
        "sources": [
            ("Strata Logging Service License", D + "strata-logging-service/activation-and-onboarding/license-overview"),
            ("Sizing for Strata Logging Service Storage", D + "strata-logging-service/activation-and-onboarding/planning/sizing"),
        ],
    },
    {
        "slug": "advanced-threat-prevention", "cat": "network-security",
        "name": "Advanced Threat Prevention",
        "tagline": "Inline IPS, anti-malware and command-and-control prevention, using deep learning to stop unknown attacks.",
        "chips": ["CDSS", "IPS", "Inline deep learning"],
        "summary": """<p>Advanced Threat Prevention (ATP) is the intrusion prevention service for NGFWs and Prisma Access. It includes the classic
signature-based protections (vulnerability protection, antivirus, anti-spyware and command-and-control blocking) and adds
cloud-based machine learning and deep learning that inspect traffic inline. That lets it block zero-day exploits and evasive
command-and-control on the first attempt, not after a sandbox verdict.</p>""",
        "capabilities": [
            "Vulnerability protection, antivirus, anti-spyware, and C2 blocking using known-bad IPs and domains.",
            "Inline deep learning against zero-day exploits, including obfuscated SQL and command injection.",
            "Detection of evasive C2 (custom protocols, tunneling) from traffic patterns, not just signatures.",
            "<strong>ATP Plus:</strong> Frontier Virtual Patching, which uses frontier AI models to protect against vulnerabilities that haven't been disclosed or patched yet. Signatures are kept in the cloud so they can't be reverse-engineered.",
        ],
        "analogy": """<p>Signature-based IPS is a <strong>wanted-poster wall</strong>: it catches known faces. Advanced Threat Prevention adds a
<strong>behavioral profiler</strong> at the door who spots someone acting like a burglar even if they've never been caught before.
ATP Plus adds a team that finds the <em>unlocked windows</em> in your software before the burglars do, and quietly boards them up.</p>""",
        "design": [
            "ATP is part of every datasheet's Threat Prevention throughput figure, so size the firewall with it enabled.",
            "Without decryption, it can't see inside encrypted traffic, so pair it with a decryption policy.",
            "Inline cloud analysis requires the device certificate and outbound connectivity to the Palo Alto Networks cloud.",
            "Required for DNS Security (both tiers rely on the threat prevention subsystem).",
        ],
        "license_model": "Per-firewall subscription (or included with Prisma Access), in ATP and ATP Plus tiers; also part of the Precision AI Pro Bundle.",
        "licensing": [
            "The standard <strong>Threat Prevention</strong> license is end-of-sale for new customers; everything it did is included in ATP.",
            "<strong>ATP Plus</strong> adds Frontier Virtual Patching. Ways to get it: upgrade from ATP (credit for the ATP time remaining), an ATP Plus add-on to an ELA, or an add-on to the Core Security or Precision AI bundles. It is also a Prisma Access add-on.",
            "Frontier Virtual Patching runs on PA-Series hardware with PAN-OS 12.2.4 or later. On VM-Series, ATP Plus is available only through Software NGFW credits (VM Flex), not fixed VM-Series licenses.",
            "A Threat Prevention or ATP license is a prerequisite for Advanced DNS Security.",
            "Bought individually or in bundles such as the Precision AI Pro Bundle.",
        ],
        "related": ["advanced-wildfire", "advanced-dns-security", "advanced-url-filtering", "ngfw-hardware"],
        "sources": [
            ("Advanced Threat Prevention License Options", D + "advanced-threat-prevention/activation-and-onboarding/threat-prevention-license-options"),
            ("Precision AI Pro Bundle datasheet", None),
        ],
    },
    {
        "slug": "advanced-wildfire", "cat": "network-security",
        "name": "Advanced WildFire",
        "tagline": "Cloud malware analysis: sandboxing plus machine learning that turns unknown files into protections.",
        "chips": ["CDSS", "Sandbox", "Inline ML"],
        "summary": """<p>Advanced WildFire analyzes files that firewalls, Prisma Access and other products send it, using static analysis,
dynamic sandboxing and machine learning. When it finds new malware, it creates protections and shares them across the global
customer base. Inline ML on the firewall can also block many malicious files before analysis finishes.</p>""",
        "capabilities": [
            "Analysis of executables, documents, scripts, archives, Mach-O and email (EML) files, among others.",
            "Inline ML models on the firewall for real-time prevention of variants.",
            "Regional clouds, plus US Government and Public Sector clouds for regulated customers.",
            "<strong>WF-500B appliance</strong> for a private, on-premises WildFire cloud when files can't leave the network.",
        ],
        "analogy": """<p>WildFire is a <strong>bomb-disposal lab</strong>. Suspicious packages go to the lab, get detonated safely, and once one
turns out to be a bomb, every checkpoint in the world gets its description within minutes. Inline ML is the
sniffer dog at the checkpoint that catches many bombs before they ever need to go to the lab.</p>""",
        "design": [
            "Choose the WildFire cloud region to meet data-residency needs; macOS samples can now be routed regionally too.",
            "Air-gapped or highly regulated? The WF-500B appliance analyzes up to about 14,000 samples a day across 52 VM instances (on supported PAN-OS releases).",
            "Use decryption so files inside TLS sessions can be forwarded.",
        ],
        "license_model": "Per-firewall subscription (included with Prisma Access); part of the Precision AI Pro Bundle. Cloud NGFW bills it as an add-on.",
        "licensing": [
            "Activate on the firewall, then <strong>commit</strong> to start forwarding and enforcement.",
            "On Cloud NGFW for AWS, standard WildFire is no longer sold for new deployments from September 1, 2026. Advanced WildFire is the integrated add-on.",
            "The WF-500B is a separately purchased appliance.",
        ],
        "related": ["advanced-threat-prevention", "advanced-url-filtering", "cloud-ngfw"],
        "sources": [
            ("Advanced WildFire Powered by Precision AI", D + "advanced-wildfire/administration"),
            ("About the WildFire Appliance", D + "advanced-wildfire/wildfire-appliance/wildfire-appliance-overview/about-the-wildfire-appliance"),
            ("Activate Subscription Licenses", D + "ngfw/getting-started/ngfw-compatible-subscriptions/activate-subscription-licenses"),
        ],
    },
    {
        "slug": "advanced-url-filtering", "cat": "network-security",
        "name": "Advanced URL Filtering",
        "tagline": "Web filtering with the PAN-DB database plus real-time analysis of new and malicious URLs.",
        "chips": ["CDSS", "PAN-DB", "Inline analysis"],
        "summary": """<p>Advanced URL Filtering classifies web traffic into categories using PAN-DB, Palo Alto Networks' URL database, for
fast lookups. It adds real-time, inline analysis of URLs and pages that aren't in the database yet, which matters because most
phishing and malware sites are brand new. It is also how policy blocks credential phishing and controls risky website categories.</p>""",
        "capabilities": [
            "PAN-DB categorization and URL category-based policy and decryption rules.",
            "Inline, real-time analysis of unknown URLs and malicious pages.",
            "Protection against malicious URLs and IP addresses.",
        ],
        "analogy": """<p>PAN-DB is a <strong>city map with every known neighborhood labeled</strong> (news, banking, gambling, malware). Advanced URL
Filtering adds a <strong>scout who visits any brand-new street the moment someone asks for directions</strong>, and labels it
before your user arrives.</p>""",
        "design": [
            "URL categories drive decryption policy (for example, don't decrypt health or finance categories), so design both together.",
            "Available on NGFWs (hardware and virtual), Prisma Access, and Cloud NGFW for AWS and Azure.",
        ],
        "license_model": "Per-firewall subscription for NGFWs and Cloud NGFW for Azure; included in every Prisma Access and Cloud NGFW for AWS license.",
        "licensing": [
            "NGFWs and Cloud NGFW for Azure require the Advanced URL Filtering subscription.",
            "All Prisma Access licenses and Cloud NGFW for AWS include Advanced URL Filtering capabilities.",
            "Commit after activation to start enforcement. It's also part of the Precision AI Pro Bundle.",
        ],
        "related": ["advanced-dns-security", "advanced-threat-prevention", "prisma-access"],
        "sources": [
            ("Activate Advanced URL Filtering License", D + "advanced-url-filtering/administration/configuring-url-filtering/activate-url-filtering-license"),
        ],
    },
    {
        "slug": "advanced-dns-security", "cat": "network-security",
        "name": "Advanced DNS Security",
        "tagline": "Stops attacks that use DNS: malicious domains, tunneling, C2 and DNS hijacking.",
        "chips": ["CDSS", "DNS", "Precision AI"],
        "summary": """<p>Almost every attack uses DNS at some point, to find its command-and-control server, to exfiltrate data by tunneling,
or to send users to a lookalike domain. Advanced DNS Security checks DNS requests and responses inline against cloud intelligence and
ML models. It catches newly registered and algorithmically generated domains, DNS tunneling and C2, and (in the Advanced tier) DNS
hijacking, where responses are changed to point somewhere malicious.</p>""",
        "capabilities": [
            "Real-time domain analysis and sinkholing of malicious DNS queries.",
            "Detection of DNS tunneling, C2 and newly seen malicious domains.",
            "Advanced tier: inspection of DNS <em>responses</em> to detect hijacking.",
            "<strong>Advanced DNS Security Resolver:</strong> a cloud DNS resolver you forward internet-bound DNS to, with no firewall needed.",
        ],
        "analogy": """<p>DNS is the <strong>phone book</strong> the internet uses. Advanced DNS Security is an operator who listens to every number you
ask for, refuses to connect calls to known scammers, notices when someone keeps dialing nonsense numbers to smuggle messages out
(tunneling), and catches it when someone has swapped a page in the phone book (hijacking).</p>""",
        "design": [
            "On firewalls it relies on the threat prevention engine, so it requires Threat Prevention or ATP.",
            "Use sinkholing to identify infected hosts from logs.",
            "Branches or users without a firewall in path? The Resolver service provides protection as a DNS service.",
        ],
        "license_model": "Per-firewall subscription (requires Threat Prevention or ATP). The Resolver is licensed per user per year.",
        "licensing": [
            "The standard <strong>DNS Security</strong> license is end-of-sale; <strong>Advanced DNS Security</strong> is the current tier.",
            "<strong>Resolver:</strong> per user per year (PUPY), with an allocation of 5,000 DNS requests per user per day. Sustained overage triggers a warning, then a banner, and the account team is notified.",
            "Part of the Precision AI Pro Bundle; an integrated add-on on Cloud NGFW.",
        ],
        "related": ["advanced-threat-prevention", "advanced-url-filtering", "cloud-ngfw"],
        "sources": [
            ("Advanced DNS Security License Options", D + "dns-security/activation-and-onboarding/dns-security-license-options"),
        ],
    },
    {
        "slug": "device-security", "cat": "network-security",
        "name": "Device Security (IoT/OT)",
        "tagline": "Finds and profiles every connected device, including unmanaged IoT, medical and OT, and turns that into firewall policy.",
        "chips": ["CDSS", "IoT / OT / medical", "Device-ID"],
        "summary": """<p>Device Security (formerly IoT Security) uses the network traffic firewalls already see to identify every connected
device, including cameras, printers, infusion pumps, PLCs and building systems that can't run an agent. Machine learning
profiles each device's type, vendor, model and OS, scores its risk and vulnerabilities, and sends <strong>Device-ID</strong> mappings and
policy recommendations back to the firewall so it can enforce least-privilege access per device type.</p>""",
        "capabilities": [
            "Agentless discovery and classification (type, make, model, OS and version) using multi-tier ML.",
            "Risk and vulnerability assessment per device.",
            "IP-to-device mappings and recommended policy rules pushed to the firewall (Device-ID).",
            "Variants for Enterprise, Medical and Industrial (OT) environments.",
        ],
        "analogy": """<p>Device Security is a <strong>badge office for machines</strong>. It watches who comes and goes, works out that this one
is a security camera, that one is an MRI scanner, and that one is a factory controller, then prints each a badge that only opens the doors it
needs.</p>""",
        "design": [
            "Firewalls must run PAN-OS 10.2 or later (with the OpenConfig plugin) to provide visibility and automatic Device-ID enforcement.",
            "Coverage depends on the firewall seeing the traffic, so place sensors or firewalls where device traffic actually flows (for example, using a VM-Series metadata collector where there's no firewall in path).",
            "Requires a Strata Cloud Manager instance in the same tenant (Essentials is created automatically if missing).",
        ],
        "license_model": "Per firewall (Enterprise, Medical, OT editions), or per device learned (Device Security X).",
        "licensing": [
            "<strong>Enterprise, Medical and OT Device Security:</strong> one license per firewall.",
            "<strong>Device Security X:</strong> one device license per device learned across all tenants.",
            "Some subscriptions store data in Strata Logging Service and need one SLS license per account. The \"doesn't require data lake\" and X variants don't.",
            "There's a <strong>90-day activation grace period</strong>: the term starts at activation, or 90 days after purchase, whichever comes first.",
            "Also available through ELAs, Software NGFW credits on VM-Series, and the Precision AI Pro Bundle.",
            "Per-firewall editions work with NGFWs, VM-Series, CN-Series and Prisma Access. Device Security X works with NGFWs, VM-Series, CN-Series and VM-Series in virtual metadata collector (VMC) mode.",
            "<strong>Trials and evals</strong> run 60 days and extend in 30-day steps. Trial converts to production; eval doesn't. You can't convert between per-device (X) and per-firewall licenses, and only upgrades (such as trial to prod, or adding the data lake) are allowed mid-term.",
        ],
        "related": ["ngfw-hardware", "strata-cloud-manager", "strata-logging-service"],
        "sources": [
            ("Device Security Prerequisites", D + "iot/activation-and-onboarding/licenses-and-activation-for-iot-security/iot-security-prerequisites"),
            ("Enterprise License Agreement Add-on Activation", D + "common-services/subscription-and-tenant-management/enterprise-license-agreement-add-on-activation"),
        ],
    },
    {
        "slug": "enterprise-dlp", "cat": "network-security",
        "name": "Enterprise DLP",
        "tagline": "One cloud DLP engine and one set of data profiles across firewalls, SASE, SaaS, email, endpoints and GenAI.",
        "chips": ["CDSS", "Data security"],
        "summary": """<p>Enterprise Data Loss Prevention (E-DLP) is a cloud-delivered DLP service. Every enforcement point (NGFW, Prisma Access,
SaaS Security, email, endpoint, AI Access Security) sends content to the same engine and uses the same data patterns,
profiles and ML classifiers. A customer defines "what is sensitive" once and enforces it everywhere data moves.</p>""",
        "capabilities": [
            "Predefined data patterns plus custom patterns, ML-based document classification, and exact data matching.",
            "Shared data profiles across channels (profiles sync between products in the same Customer Support Portal account).",
            "Channels: network (NGFW and Prisma Access), SaaS API, email, endpoint (through the Prisma Agent) and GenAI apps.",
        ],
        "analogy": """<p>Enterprise DLP is <strong>one shared rulebook about what's confidential</strong>, given to every exit guard in the company
(the front door, the loading dock, the mailroom, the laptop bag check), so a confidential file is treated the same whichever way it leaves.</p>""",
        "design": [
            "Plan by channel: each enforcement point is licensed separately, so list every channel the customer cares about.",
            "Register all products in the <strong>same Customer Support Portal account</strong> to share profiles.",
            "Network DLP needs decryption to see content in TLS.",
        ],
        "license_model": "An add-on subscription per channel (enforcement point), or through bundles such as CASB-X, CASB-PA, Data Security and Prisma Pro.",
        "licensing": [
            "<strong>CASB-X:</strong> a cross-platform bundle for Prisma Access and hardware NGFWs (AI Access Security + Enterprise DLP + SaaS Security).",
            "<strong>CASB-PA:</strong> a Prisma Access add-on bundle with inline DLP.",
            "<strong>Data Security (SaaS API):</strong> SaaS Security plus DLP for data at rest in SaaS apps.",
            "<strong>Standalone:</strong> covers all supported enforcement points; 1-, 3- or 5-year terms.",
            "<strong>Email DLP</strong> requires Data Security, CASB-X or CASB-PA. <strong>Endpoint DLP</strong> requires Prisma Access.",
            "Also available in ELAs and in Prisma Pro.",
        ],
        "related": ["saas-security", "ai-access-security", "prisma-access"],
        "sources": [
            ("Enterprise DLP Licenses", D + "enterprise-dlp/activation-and-onboarding"),
        ],
    },
    {
        "slug": "saas-security", "cat": "network-security",
        "name": "SaaS Security (CASB)",
        "tagline": "Next-generation CASB: discover shadow SaaS inline, and secure data at rest in sanctioned apps through their APIs.",
        "chips": ["CASB", "SSPM", "API + inline"],
        "summary": """<p>SaaS Security is the cloud access security broker (CASB). <strong>SaaS Security Inline</strong> uses firewall and
Prisma Access traffic to discover thousands of SaaS apps (shadow IT), who uses them and how, and enforces policy recommendations.
<strong>Data Security (SaaS API)</strong> connects to sanctioned apps such as Microsoft 365, Google Workspace and Box through their
APIs to find exposed files, malware and risky sharing in data at rest. SaaS Security Posture Management (SSPM) checks the apps'
configuration.</p>""",
        "capabilities": [
            "Inline: shadow IT discovery, app risk scoring, and policy rule recommendations for NGFW and Prisma Access.",
            "API: scanning of data at rest, user activity monitoring, sharing controls, and malware detection with Advanced WildFire.",
            "DLP with Enterprise DLP; optional coverage for public cloud storage (S3, Azure Storage, GCS).",
        ],
        "analogy": """<p>Inline SaaS Security is a <strong>doorman logging every outside service employees visit</strong>. The API side is a
<strong>building inspector with keys to the company's rented storage units</strong> (the SaaS apps), checking what is stored there,
who has copies of the keys, and whether any unit's door was left open to the public.</p>""",
        "design": [
            "Inline discovery needs traffic logs in Strata Logging Service.",
            "API coverage depends on each SaaS app's API, so check the supported-apps list for the customer's apps.",
            "Use both together: inline controls data <em>in motion</em>, and the API secures data <em>at rest</em>.",
        ],
        "license_model": "Data Security is per user (1- or 3-year terms); Public Cloud Storage is by volume; Inline comes in bundles (CASB-X, CASB-PA) or as a standalone add-on.",
        "licensing": [
            "<strong>Data Security All Apps:</strong> a user-based license covering sanctioned SaaS apps (not public cloud storage), with premium support included.",
            "<strong>Public Cloud Storage add-on:</strong> volume-based visibility and control for S3, Azure Storage and Google Cloud Storage.",
            "<strong>SaaS Security Inline:</strong> through CASB-X (Prisma Access + NGFW; VM-Series needs additional credits), CASB-PA, or a standalone add-on per enforcement point.",
            "SSPM and SaaS Security Inline are included in Prisma Pro.",
            "<strong>SaaS Security Inline options:</strong> standalone for Prisma Access (mobile users and remote networks, minimum 200 users), per firewall for NGFW (each firewall processing egress traffic), or on VM-Series through credits at 20% of the firewall's credits. Prisma Access Enterprise Edition and Prisma Core also include it. All need Strata Logging Service.",
            "<strong>SSPM</strong> is per user; <strong>Behavior Threats</strong> and SSPM come with CASB-X and the CASB on Prisma Access add-on.",
            "<strong>SaaS Agent Security</strong> (securing SaaS agentic platforms) is included with CASB-X, CASB-PA and standalone SSPM; a standalone license comes only through Software NGFW credits, and it can be enabled alongside a Prisma AIRS deployment profile.",
        ],
        "related": ["enterprise-dlp", "ai-access-security", "prisma-access", "strata-logging-service"],
        "sources": [
            ("SaaS Security License Types", D + "saas-security/activation-and-onboarding/license-types"),
            ("AI Access Security Licenses (Prisma Pro contents)", D + "ai-access-security/activation-and-onboarding/ai-access-security-licenses"),
            ("SaaS Agent Security Licenses", D + "saas-agent-security/activation-and-onboarding/saas-agent-security-licenses"),
        ],
    },
    {
        "slug": "next-gen-trust-security", "cat": "network-security",
        "name": "Next-Generation Trust Security",
        "tagline": "Certificate lifecycle automation and cloud private PKI, built into Strata Cloud Manager.",
        "chips": ["Certificates / PKI", "SCM extension"],
        "summary": """<p>Public TLS certificate lifetimes keep shrinking, so certificate renewals now happen constantly, and one missed
renewal can take a firewall decryption policy, a VPN or an application offline. Next-Generation Trust Security (NGTS) extends
Strata Cloud Manager to discover every certificate across the network and infrastructure, automate issuance, renewal and
deployment, and replace hardware-based internal certificate authorities with a SaaS private PKI.</p>""",
        "capabilities": [
            "Continuous discovery of public and private certificates across servers, Kubernetes, endpoints and network appliances.",
            "Policy-driven automated issuance, renewal, deployment, rotation and validation.",
            "Works with any CA (multiple public and private CAs) and coordinates reissuance when a CA is distrusted.",
            "SaaS private PKI backed by HSMs; ACME, EST and SCEP enrollment; Microsoft auto-enrollment.",
        ],
        "analogy": """<p>Certificates are <strong>passports for machines</strong>, and passports now expire every few weeks instead of every ten
years. NGTS is the <strong>passport office that tracks every passport's expiry date and renews it automatically</strong>, so no machine
is ever turned away at the border for an expired document.</p>""",
        "design": [
            "Start with discovery to measure how many certificates there are and how close they are to expiring, then prioritize the ones that firewall decryption, GlobalProtect and SASE depend on.",
            "Map out the existing CAs. NGTS can manage them where they are and migrate private issuance to the SaaS PKI over time.",
        ],
        "license_model": "Delivered with Strata Cloud Manager; private PKI is requested from inside NGTS and scoped by Palo Alto Networks. The public docs don't list license metrics, so confirm SKUs with the account team.",
        "licensing": [
            "The datasheet positions NGTS as extending Strata Cloud Manager; check current packaging and metrics (such as certificates or devices) on the price list before quoting.",
            "<strong>Private PKI (PKI-as-a-Service)</strong> is a feature of NGTS. Request it under <em>System Settings &gt; Certificate Settings &gt; Licensing &gt; PKI</em>, choosing the connectors you need; Palo Alto Networks then scopes and provisions it.",
        ],
        "related": ["strata-cloud-manager", "ngfw-hardware"],
        "sources": [
            ("Next-Generation Trust Security datasheet", None),
            ("Prevent Certificate-Driven Outages", None),
            ("Next-Generation Trust Security documentation", D + "next-gen-trust-security"),
            ("Licensing PKI", D + "next-gen-trust-security/next-gen-trust-security/about-vaas/licensing-pki"),
        ],
    },
]
