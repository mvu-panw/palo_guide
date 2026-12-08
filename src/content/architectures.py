"""Reference-architecture enrichment: logical diagrams, design notes and guide links per product.

DIAGRAMS   id -> diagram spec (rendered by src/diagram.py; see its docstring for the format).
ARCH       product slug -> {"diagrams": [ids], "notes": [html bullets], "guides": [guide slugs], "sources": [(title, url)]}
           "notes" are summarized in our own words from the public reference-architecture guides listed in "guides".
PATTERNS   cross-product designs shown on the reference-architectures page: (diagram id, html notes, [guide slugs]).

The diagrams are our own simplified drawings of the designs the guides describe, not copies of the guides' figures.
"""

DIAGRAMS = {
    # ------------------------------------------------------------------ Network Security
    "aws-centralized": {
        "title": "VM-Series in AWS: centralized design",
        "caption": "Spoke VPCs and the enterprise attach to a transit gateway. The spokes route table sends everything to the "
                   "security VPC, where a Gateway Load Balancer spreads flows across VM-Series firewalls in two availability "
                   "zones. Inbound, outbound and VPC-to-VPC traffic all pass a firewall. The isolated design drops the transit "
                   "gateway and puts GWLB endpoints in each application VPC instead (no VPC-to-VPC path).",
        "h": 400,
        "zones": [(230, 46, 300, 150, "Security VPC"), (20, 292, 420, 98, "Application (spoke) VPCs"),
                  (460, 292, 280, 98, "Management VPC (Panorama option)")],
        "nodes": [("inet", 30, 70, 140, 44, "Internet", "ext"),
                  ("gwlb", 250, 92, 110, 44, "GWLB|+ endpoints per AZ", "ext"),
                  ("fw1", 400, 70, 115, 40, "VM-Series|AZ a", "pan"),
                  ("fw2", 400, 140, 115, 40, "VM-Series|AZ b", "pan"),
                  ("scm", 575, 64, 165, 48, "Strata Cloud Manager|config and monitoring", "pan"),
                  ("sls", 575, 140, 165, 44, "Strata Logging Service", "pan"),
                  ("tgw", 262, 222, 190, 48, "Transit gateway|route tables: spokes, security", "ext"),
                  ("ent", 20, 222, 200, 48, "Prisma Access / data center|VPN or Direct Connect", "ext"),
                  ("sp1", 40, 322, 170, 52, "App VPC 1|workloads across AZs", "ext"),
                  ("sp2", 250, 322, 170, 52, "App VPC 2", "ext"),
                  ("pano", 480, 322, 240, 52, "Panorama + Log Collectors|alternative to SCM and SLS", "pan")],
        "edges": [("sp1", "tgw", "", "<flow"), ("sp2", "tgw", "", "<flow"), ("ent", "tgw", "", "<tunnel"),
                  ("tgw", "gwlb", "default route", "<flow"), ("gwlb", "fw1", "", "<flow"), ("gwlb", "fw2", "", "<flow"),
                  ("fw1", "inet", "outbound (NAT on firewall)", "flow", (457, 22), (100, 22)),
                  ("scm", "fw1", "", "mgmt"), ("fw2", "sls", "logs", "log"), ("pano", "fw2", "or Panorama", "mgmt")],
    },
    "cloud-hub-dedicated": {
        "title": "VM-Series in Azure, Google Cloud and OCI: hub-and-spoke, dedicated-inbound option",
        "caption": "The hub (Azure transit VNet, Google Cloud security project, or OCI security VCN) holds all firewalls and no "
                   "applications. One firewall set behind a public load balancer takes inbound traffic; a second set behind an "
                   "internal load balancer takes outbound and east-west traffic. Spokes connect by VNet peering (Azure), VPC "
                   "peering or Shared VPC (Google Cloud) or a DRG (OCI). The common-firewall option merges both sets into one, "
                   "which the guides suggest only for proofs of concept and small deployments.",
        "h": 350,
        "zones": [(200, 20, 360, 250, "Hub: transit VNet / security project / security VCN"), (590, 20, 160, 250, "Spokes")],
        "nodes": [("inet", 20, 60, 140, 44, "Internet", "ext"),
                  ("plb", 215, 50, 152, 44, "Public load balancer", "ext"),
                  ("fin", 400, 50, 140, 44, "Inbound VM-Series|firewall set 1", "pan"),
                  ("ilb", 392, 170, 162, 44, "Internal load balancer", "ext"),
                  ("fout", 210, 170, 160, 44, "Outbound + east-west|firewall set 2", "pan"),
                  ("sp1", 605, 46, 130, 44, "Spoke 1|application", "ext"),
                  ("sp2", 605, 122, 130, 44, "Spoke 2|application", "ext"),
                  ("sp3", 605, 198, 130, 44, "Spoke 3|application", "ext"),
                  ("mgmt", 220, 292, 320, 44, "SCM or Panorama|config, plus logs to SLS", "pan")],
        "edges": [("inet", "plb", "inbound", "flow"), ("plb", "fin", "", "flow"), ("fin", "sp1", "", "flow"),
                  ("sp2", "ilb", "", "<flow"), ("sp3", "ilb", "", "<flow"), ("ilb", "fout", "", "<flow"),
                  ("fout", "inet", "outbound", "flow"), ("mgmt", "fout", "", "mgmt")],
    },
    "cloudngfw-aws": {
        "title": "Cloud NGFW for AWS: combined model",
        "caption": "Cloud NGFW runs in a Palo Alto Networks-managed account, and you steer traffic to it through NGFW endpoints "
                   "(GWLB endpoints) in your VPCs over AWS PrivateLink. In the combined model, inbound traffic is inspected by "
                   "an endpoint in each application VPC, while east-west and outbound traffic go through the transit gateway "
                   "to endpoints in an inspection VPC. The centralized model instead brings inbound traffic into the security "
                   "VPC first.",
        "h": 420,
        "zones": [(20, 70, 330, 150, "Application VPC"), (420, 16, 320, 120, "Palo Alto Networks-managed"),
                  (420, 190, 320, 110, "Inspection VPC")],
        "nodes": [("inet", 200, 14, 130, 36, "Internet", "ext"),
                  ("app", 40, 110, 140, 44, "App subnet|LB + workloads", "ext"),
                  ("ep1", 200, 110, 130, 44, "NGFW endpoint", "pan"),
                  ("ngfw", 450, 50, 170, 48, "Cloud NGFW resource|scales automatically", "pan"),
                  ("ep2", 450, 228, 260, 44, "NGFW endpoints|east-west and outbound", "pan"),
                  ("tgw", 200, 262, 130, 44, "Transit gateway", "ext"),
                  ("spokes", 20, 262, 140, 44, "Other VPCs", "ext"),
                  ("mgmt", 450, 360, 260, 44, "Rulestacks, Panorama or SCM|policy management", "pan")],
        "edges": [("inet", "ep1", "inbound", "flow"), ("ep1", "app", "", "flow"),
                  ("ep1", "ngfw", "PrivateLink", "<tunnel"), ("app", "tgw", "", "<flow"), ("spokes", "tgw", "", "<flow"),
                  ("tgw", "ep2", "", "<flow"), ("ep2", "ngfw", "PrivateLink", "<tunnel"),
                  ("mgmt", "ngfw", "", "mgmt", (730, 382), (730, 74))],
    },
    "cloudngfw-azure": {
        "title": "Cloud NGFW for Azure: Virtual WAN and VNet designs",
        "caption": "In the Virtual WAN design, Cloud NGFW sits in the vWAN hub and routing intent sends private and internet "
                   "traffic through it. In the VNet design, it sits in a hub VNet (at least a /25 with two /26 subnets, one "
                   "public and one private) and user-defined routes on spoke subnets point to its private IP. The two designs "
                   "are alternatives, chosen by whether the customer runs Virtual WAN.",
        "h": 300,
        "zones": [(230, 30, 300, 170, "Virtual WAN hub (or hub VNet)")],
        "nodes": [("sp1", 20, 40, 160, 44, "Spoke VNet 1", "ext"), ("sp2", 20, 120, 160, 44, "Spoke VNet 2", "ext"),
                  ("br", 20, 220, 160, 44, "Branches|VPN, ExpressRoute", "ext"),
                  ("ngfw", 270, 80, 220, 56, "Cloud NGFW|routing intent or UDRs", "pan"),
                  ("inet", 580, 60, 160, 44, "Internet", "ext"),
                  ("mgmt", 580, 200, 160, 52, "Panorama or Azure|policy + Log Analytics", "pan")],
        "edges": [("sp1", "ngfw", "", "<flow"), ("sp2", "ngfw", "", "<flow"), ("br", "ngfw", "", "<tunnel"),
                  ("ngfw", "inet", "", "flow"), ("mgmt", "ngfw", "", "mgmt")],
    },
    "k8s-container-fw": {
        "title": "Container firewall in Kubernetes",
        "caption": "The PAN-CNI plugin redirects pod traffic to a container firewall pod on each node (a DaemonSet), so flows "
                   "between namespaces and out of the cluster are inspected. The guides offer two models: Dedicated Container "
                   "Firewall, for clusters that rely on active/standby stateful failover, and Combined Perimeter and Container "
                   "Firewall, which adds a perimeter firewall for inbound traffic and suits environments that rely on load "
                   "balancers.",
        "h": 380,
        "zones": [(20, 20, 560, 340, "Kubernetes cluster"), (40, 50, 250, 290, "Worker node 1"),
                  (310, 50, 250, 290, "Worker node 2")],
        "nodes": [("a1", 60, 80, 100, 40, "App pod", "ext"), ("b1", 170, 80, 100, 40, "App pod", "ext"),
                  ("c1", 60, 150, 210, 40, "PAN-CNI plugin|redirects pod traffic", "pan"),
                  ("f1", 60, 230, 210, 44, "Container firewall|DaemonSet pod", "pan"),
                  ("a2", 330, 80, 100, 40, "App pod", "ext"), ("b2", 440, 80, 100, 40, "App pod", "ext"),
                  ("c2", 330, 150, 210, 40, "PAN-CNI plugin", "pan"),
                  ("f2", 330, 230, 210, 44, "Container firewall|DaemonSet pod", "pan"),
                  ("mgmt", 600, 60, 150, 52, "SCM or Panorama|config + logs", "pan"),
                  ("per", 600, 200, 150, 52, "Perimeter firewall|combined model", "pan"),
                  ("inet", 600, 310, 150, 40, "Internet / LB", "ext")],
        "edges": [("a1", "c1", "", "flow"), ("b1", "c1", "", "flow"), ("c1", "f1", "", "<flow"),
                  ("a2", "c2", "", "flow"), ("b2", "c2", "", "flow"), ("c2", "f2", "", "<flow"),
                  ("mgmt", "f2", "", "mgmt", (675, 180), (560, 180)), ("inet", "per", "inbound", "flow"),
                  ("per", "f2", "", "flow")],
    },
    "ngfw-cluster": {
        "title": "PA-Series NGFW clustering",
        "caption": "Two fifth-generation chassis (PA-7500, and PA-5500 in the newest guide) act as one virtual firewall: active/"
                   "active in the data plane, active/passive in the control plane. A single inter-firewall link over the HSCI "
                   "ports (400 Gbps recommended) replaces the legacy HA1, HA2 and HA3 links, and the management interfaces act "
                   "as a backup heartbeat for split-brain detection. Neighbors attach with multi-chassis link aggregation "
                   "(MC-LAG). Panorama, with the cluster plugin 2.0 or later, configures the cluster.",
        "h": 330,
        "nodes": [("s1", 200, 20, 160, 40, "Core switch / router A", "ext"), ("s2", 440, 20, 160, 40, "Core switch / router B", "ext"),
                  ("fa", 200, 140, 160, 56, "Firewall A|cluster leader", "pan"),
                  ("fb", 440, 140, 160, 56, "Firewall B|cluster follower", "pan"),
                  ("d1", 200, 270, 160, 40, "Distribution A", "ext"), ("d2", 440, 270, 160, 40, "Distribution B", "ext"),
                  ("pano", 20, 148, 140, 40, "Panorama|cluster plugin", "pan")],
        "edges": [("s1", "fa", "MC-LAG", "<flow"), ("s1", "fb", "", "<flow"), ("s2", "fa", "", "<flow"), ("s2", "fb", "", "<flow"),
                  ("fa", "fb", "IFL (HSCI)", "<tunnel"), ("fa", "d1", "MC-LAG", "<flow"), ("fa", "d2", "", "<flow"),
                  ("fb", "d1", "", "<flow"), ("fb", "d2", "", "<flow"), ("pano", "fa", "", "mgmt")],
    },
    "mgmt-plane": {
        "title": "Management and logging plane",
        "caption": "Strata Cloud Manager is the single cloud console for NGFWs, VM-Series, Prisma Access, Prisma SD-WAN and "
                   "Prisma Browser. Every enforcement point sends logs to Strata Logging Service, and Cloud Identity Engine "
                   "supplies users and groups for policy. Panorama remains an on-premises or cloud-VM alternative for "
                   "firewalls, and SCM can also give visibility into Panorama-managed firewalls.",
        "h": 350,
        "nodes": [("cie", 20, 20, 180, 52, "Cloud Identity Engine|users and groups", "pan"),
                  ("scm", 250, 20, 260, 52, "Strata Cloud Manager|policy, config, AIOps, dashboards", "pan"),
                  ("hw", 20, 180, 130, 48, "NGFW|hardware", "pan"), ("vm", 165, 180, 130, 48, "VM-Series", "pan"),
                  ("pa", 310, 180, 130, 48, "Prisma Access", "pan"), ("sd", 455, 180, 130, 48, "Prisma SD-WAN|ION devices", "pan"),
                  ("pb", 600, 180, 140, 48, "Prisma Browser", "pan"),
                  ("pano", 20, 290, 200, 48, "Panorama (alternative)|for firewalls", "pan"),
                  ("sls", 520, 290, 220, 48, "Strata Logging Service|cloud log store", "pan")],
        "edges": [("cie", "scm", "identity", "mgmt"), ("scm", "hw", "", "mgmt"), ("scm", "vm", "", "mgmt"), ("scm", "pa", "", "mgmt"),
                  ("scm", "sd", "", "mgmt"), ("scm", "pb", "", "mgmt"), ("pano", "hw", "", "mgmt"), ("pano", "vm", "", "mgmt"),
                  ("hw", "sls", "", "log"), ("vm", "sls", "", "log"), ("pa", "sls", "", "log"), ("sd", "sls", "", "log"),
                  ("pb", "sls", "", "log")],
    },
    "panorama": {
        "title": "Panorama deployment",
        "caption": "An HA pair of Panorama appliances or VMs in Management Only mode pushes device groups (policy) and template "
                   "stacks (network and device settings) to firewalls everywhere. Dedicated Log Collectors in a collector group "
                   "hold the logs, or firewalls can forward to Strata Logging Service instead. In public cloud, the guides put "
                   "Panorama in its own management VPC or VNet.",
        "h": 300,
        "nodes": [("p1", 40, 20, 170, 48, "Panorama (active)|Management Only mode", "pan"),
                  ("p2", 240, 20, 170, 48, "Panorama (passive)|HA peer", "pan"),
                  ("lc", 520, 20, 220, 48, "Log Collector group|M-Series or Panorama VM", "pan"),
                  ("dc", 40, 230, 200, 48, "Data-center firewalls|device group + template stack", "pan"),
                  ("br", 280, 230, 200, 48, "Branch firewalls", "pan"),
                  ("cl", 520, 230, 220, 48, "VM-Series in public cloud", "pan")],
        "edges": [("p1", "p2", "HA sync", "<mgmt"), ("p1", "dc", "", "mgmt"), ("p1", "br", "", "mgmt"), ("p1", "cl", "", "mgmt"),
                  ("dc", "lc", "", "log"), ("br", "lc", "", "log"), ("cl", "lc", "logs", "log")],
    },
    "device-security": {
        "title": "Device Security data flow",
        "caption": "NGFWs, Prisma Access and Prisma SD-WAN IONs see device traffic and send logs to Strata Logging Service. "
                   "Device Security profiles each device with machine learning, scores its risk, and returns Device-ID "
                   "attributes and policy recommendations for the firewalls to enforce.",
        "h": 310,
        "nodes": [("dev", 20, 80, 170, 52, "IoT, OT and medical|devices", "ext"),
                  ("ngfw", 250, 20, 180, 44, "NGFW|Device-ID", "pan"), ("pa", 250, 80, 180, 44, "Prisma Access", "pan"),
                  ("ion", 250, 140, 180, 44, "Prisma SD-WAN ION", "pan"),
                  ("sls", 520, 80, 220, 44, "Strata Logging Service", "pan"),
                  ("ds", 250, 236, 240, 52, "Device Security|profiles, risk, policy recommendations", "pan")],
        "edges": [("dev", "ngfw", "", "flow"), ("dev", "pa", "", "flow"), ("dev", "ion", "", "flow"),
                  ("ngfw", "sls", "", "log"), ("pa", "sls", "", "log"), ("ion", "sls", "", "log"), ("sls", "ds", "", "log"),
                  ("ds", "ngfw", "Device-ID, policy", "mgmt", (215, 262), (215, 42))],
    },
    "dlp": {
        "title": "Enterprise DLP: one detection service, many enforcement points",
        "caption": "Each enforcement point sends files and text to the same cloud DLP service and enforces its verdict, so one "
                   "set of data profiles (patterns, ML classifiers, document fingerprints) covers the network, SaaS, browser, "
                   "endpoint and email channels. Policy is configured once in Strata Cloud Manager.",
        "h": 300,
        "nodes": [("scm", 290, 20, 200, 40, "Strata Cloud Manager|one policy", "pan"),
                  ("dlp", 290, 126, 200, 56, "Enterprise DLP service|shared data profiles", "pan"),
                  ("ngfw", 20, 50, 180, 44, "NGFW", "pan"), ("pa", 20, 132, 180, 44, "Prisma Access", "pan"),
                  ("pb", 20, 214, 180, 44, "Prisma Browser", "pan"),
                  ("saas", 580, 50, 160, 44, "SaaS Security|API scanning", "pan"),
                  ("ep", 580, 132, 160, 44, "Endpoint DLP", "pan"), ("em", 580, 214, 160, 44, "Email DLP", "pan")],
        "edges": [("scm", "dlp", "", "mgmt"), ("ngfw", "dlp", "content → verdict", "<flow"), ("pa", "dlp", "", "<flow"),
                  ("pb", "dlp", "", "<flow"), ("saas", "dlp", "", "<flow"), ("ep", "dlp", "", "<flow"), ("em", "dlp", "", "<flow")],
    },
    "ngts": {
        "title": "Certificate lifecycle management with NGTS",
        "caption": "Next-Gen Trust Security runs inside Strata Cloud Manager. Discovery (network scans and a Kubernetes discovery "
                   "agent) builds the certificate inventory, and issuing templates plus ACME servers connect to public and "
                   "private certificate authorities so renewals happen automatically.",
        "h": 300,
        "nodes": [("ngts", 270, 20, 220, 56, "Next-Gen Trust Security|in Strata Cloud Manager", "pan"),
                  ("pub", 580, 20, 160, 44, "Public CAs", "ext"), ("priv", 580, 90, 160, 44, "Private CAs|existing PKI", "ext"),
                  ("acme", 270, 130, 220, 44, "ACME servers|+ issuing templates", "pan"),
                  ("web", 20, 240, 170, 48, "Web servers and|load balancers", "ext"),
                  ("k8s", 210, 240, 170, 48, "Kubernetes|discovery agent", "ext"),
                  ("srv", 400, 240, 170, 48, "Other TLS endpoints", "ext"),
                  ("disc", 20, 130, 200, 44, "Discovery|inventory and expiry", "pan")],
        "edges": [("ngts", "pub", "", "<flow"), ("ngts", "priv", "", "<flow"), ("ngts", "acme", "", "mgmt"),
                  ("acme", "web", "", "flow"), ("acme", "k8s", "issue / renew", "flow"), ("acme", "srv", "", "flow"),
                  ("disc", "ngts", "", "log")],
    },
    # ------------------------------------------------------------------ SASE
    "prisma-access": {
        "title": "Prisma Access building blocks",
        "caption": "Mobile users connect to mobile-user locations; branches connect to remote-network security processing "
                   "nodes over IPsec (or automatically from Prisma SD-WAN). Private apps are reached through service connections "
                   "(routed IPsec with BGP, two-way traffic) or ZTNA Connectors (automated tunnels, app targets defined by FQDN "
                   "or subnet). Strata Cloud Manager, Cloud Identity Engine and Strata Logging Service sit alongside.",
        "h": 360,
        "zones": [(250, 104, 260, 176, "Prisma Access (cloud)")],
        "nodes": [("scm", 250, 20, 260, 52, "SCM + Cloud Identity Engine|+ Strata Logging Service", "pan"),
                  ("mu", 270, 134, 220, 40, "Mobile-user locations", "pan"),
                  ("rn", 270, 184, 220, 40, "Remote-network SPNs", "pan"),
                  ("sc", 270, 234, 220, 36, "Service connections", "pan"),
                  ("users", 20, 110, 190, 52, "Mobile users|GlobalProtect, agent, proxy", "ext"),
                  ("branch", 20, 190, 190, 48, "Branches|IPsec or Prisma SD-WAN", "ext"),
                  ("inet", 570, 40, 170, 44, "Internet and SaaS", "ext"),
                  ("dc", 570, 196, 170, 48, "Data center / cloud|private apps", "ext"),
                  ("ztna", 570, 296, 170, 48, "ZTNA Connector|VM next to the apps", "pan")],
        "edges": [("scm", "mu", "", "mgmt"), ("users", "mu", "", "tunnel"), ("branch", "rn", "", "tunnel"),
                  ("mu", "inet", "", "flow"), ("sc", "dc", "IPsec + BGP", "<tunnel"), ("ztna", "sc", "auto tunnels", "tunnel", (380, 320)),
                  ("ztna", "dc", "", "flow")],
    },
    "mobile-user-modes": {
        "title": "Mobile-user connection options",
        "caption": "Tunnel mode: the GlobalProtect app (or Prisma Access Agent) gets its configuration and HIP checks from the "
                   "portal, then tunnels all traffic to a gateway, a Prisma Access mobile-user location or an NGFW. Explicit "
                   "proxy: the browser follows a PAC file and sends only web traffic to the Prisma Access proxy, with no agent "
                   "needed. Both use Cloud Identity Engine for user and group information.",
        "h": 300,
        "nodes": [("gp", 20, 40, 190, 52, "Laptop|GlobalProtect / Prisma Agent", "ext"),
                  ("portal", 270, 16, 200, 44, "Portal|config + HIP profile", "pan"),
                  ("gw", 270, 104, 200, 52, "Gateway|Prisma Access or NGFW", "pan"),
                  ("apps", 550, 40, 190, 44, "Private apps", "ext"),
                  ("inet", 550, 160, 190, 44, "Internet and SaaS", "ext"),
                  ("br", 20, 226, 190, 52, "Browser|PAC file (explicit proxy)", "ext"),
                  ("proxy", 270, 226, 200, 52, "Explicit proxy|Prisma Access", "pan")],
        "edges": [("gp", "portal", "1. config", "flow"), ("gp", "gw", "2. tunnel", "tunnel"), ("gw", "inet", "", "flow"),
                  ("gw", "apps", "", "flow"), ("br", "proxy", "web only", "flow"), ("proxy", "inet", "", "flow")],
    },
    "sdwan": {
        "title": "Prisma SD-WAN with Prisma Access",
        "caption": "Branch ION devices build overlay VPNs across every WAN transport to data-center ION clusters (the hubs) and "
                   "connect to Prisma Access remote networks automatically for internet and SaaS. A branch gateway site is a "
                   "spoke that also acts as a regional hub for the branches near it. Strata Cloud Manager is the controller.",
        "h": 340,
        "zones": [(230, 20, 140, 280, "WAN transports")],
        "nodes": [("b1", 20, 30, 170, 52, "Branch ION|basic branch", "pan"), ("b2", 20, 130, 170, 52, "Branch ION|basic branch", "pan"),
                  ("bg", 20, 240, 170, 52, "Branch gateway|regional hub", "pan"),
                  ("mpls", 245, 60, 110, 40, "MPLS", "ext"), ("net", 245, 190, 110, 40, "Internet / LTE", "ext"),
                  ("dcion", 420, 30, 170, 52, "DC ION cluster|data-center hub", "pan"),
                  ("dc", 620, 30, 120, 52, "Data-center|apps", "ext"),
                  ("pa", 420, 160, 170, 52, "Prisma Access|remote network", "pan"),
                  ("saas", 620, 160, 120, 52, "Internet|and SaaS", "ext"),
                  ("scm", 420, 280, 170, 44, "Strata Cloud Manager|controller", "pan")],
        "edges": [("b1", "mpls", "", "<flow"), ("b1", "net", "", "<flow"), ("b2", "mpls", "", "<flow"), ("b2", "net", "", "<flow"),
                  ("bg", "net", "", "<flow"), ("mpls", "dcion", "overlay VPN", "<tunnel"), ("net", "dcion", "", "<tunnel"),
                  ("net", "pa", "IPsec (auto)", "<tunnel"), ("dcion", "dc", "", "flow"), ("pa", "saas", "", "flow"),
                  ("scm", "bg", "", "mgmt")],
    },
    "prisma-browser": {
        "title": "Prisma Browser access paths",
        "caption": "Prisma Browser enforces controls inside the browser (copy, paste, download, upload, screenshots), with "
                   "different permissions for managed and unmanaged devices. It can reach SaaS directly or through Prisma Access "
                   "for full inspection. Private apps, including non-web apps, are reached through the Prisma Browser "
                   "Connector, which uses two redundant ZTNA connectors. Users sign in through Cloud Identity Engine (for "
                   "example with Entra ID), and logs go to Strata Logging Service.",
        "h": 320,
        "nodes": [("man", 20, 40, 180, 52, "Managed device|Prisma Browser", "pan"),
                  ("unm", 20, 150, 180, 52, "Unmanaged / contractor|Prisma Browser", "pan"),
                  ("cie", 20, 260, 180, 44, "Cloud Identity Engine|→ Entra ID", "pan"),
                  ("saas", 560, 20, 180, 44, "SaaS and web apps", "ext"),
                  ("pa", 300, 110, 190, 52, "Prisma Access|optional full inspection", "pan"),
                  ("sls", 560, 120, 180, 44, "Strata Logging Service", "pan"),
                  ("conn", 300, 230, 190, 52, "Prisma Browser Connector|redundant ZTNA connectors", "pan"),
                  ("apps", 560, 230, 180, 52, "Private apps|web and non-web", "ext")],
        "edges": [("man", "saas", "in-browser controls", "flow"), ("unm", "pa", "", "tunnel"), ("unm", "conn", "", "tunnel"),
                  ("conn", "apps", "", "flow"), ("pa", "saas", "", "flow"), ("pa", "sls", "", "log"),
                  ("unm", "cie", "sign-in", "mgmt")],
    },
    "adem": {
        "title": "ADEM: measuring every segment",
        "caption": "The ADEM agent on the endpoint (or a Prisma SD-WAN ION at a branch) runs synthetic tests to each application "
                   "and measures every hop: device, Wi-Fi or LAN, ISP, Prisma Access and the app. Strata Cloud Manager turns "
                   "the results into experience scores and AI-assisted root cause.",
        "h": 270,
        "nodes": [("dev", 20, 60, 120, 48, "Endpoint|ADEM agent", "pan"), ("wifi", 165, 60, 110, 48, "Wi-Fi / LAN", "ext"),
                  ("isp", 300, 60, 100, 48, "ISP", "ext"), ("pa", 425, 60, 140, 48, "Prisma Access", "pan"),
                  ("app", 590, 60, 150, 48, "SaaS / private app", "ext"),
                  ("ion", 165, 190, 140, 48, "Branch ION|remote-site tests", "pan"),
                  ("scm", 425, 190, 200, 48, "Strata Cloud Manager|scores + root cause", "pan")],
        "edges": [("dev", "wifi", "", "flow"), ("wifi", "isp", "", "flow"), ("isp", "pa", "", "flow"), ("pa", "app", "", "flow"),
                  ("ion", "pa", "", "tunnel"), ("dev", "scm", "test results", "log"), ("ion", "scm", "", "log")],
    },
    # ------------------------------------------------------------------ AI Security
    "airs-network": {
        "title": "Prisma AIRS AI Runtime Firewall in AWS",
        "caption": "AI Runtime Security instances sit in a dedicated security VPC behind a Gateway Load Balancer, in an Auto "
                   "Scaling group spread across availability zones. The transit gateway sends spoke-to-spoke, spoke-to-"
                   "enterprise and outbound traffic from AI apps and agents through them, so prompts, model responses and "
                   "tool calls are inspected. The Azure and Google Cloud guides follow the same hub-and-spoke idea with their "
                   "own load balancers.",
        "h": 370,
        "zones": [(250, 20, 260, 150, "Security VPC"), (20, 180, 200, 170, "Application VPCs")],
        "nodes": [("gwlb", 268, 62, 90, 44, "GWLB", "ext"),
                  ("r1", 380, 40, 115, 44, "AI Runtime|instance AZ a", "pan"),
                  ("r2", 380, 108, 115, 44, "AI Runtime|instance AZ b", "pan"),
                  ("tgw", 270, 220, 140, 44, "Transit gateway", "ext"),
                  ("app", 40, 210, 160, 48, "GenAI app|VMs or containers", "ext"),
                  ("agent", 40, 280, 160, 48, "AI agents|tools, MCP", "ext"),
                  ("model", 560, 30, 180, 52, "Model endpoints|Bedrock, SageMaker, APIs", "ext"),
                  ("inet", 560, 120, 180, 44, "Internet and SaaS tools", "ext"),
                  ("ent", 560, 210, 180, 48, "Enterprise|VPN, Direct Connect, SASE", "ext"),
                  ("scm", 270, 306, 240, 44, "SCM + Strata Logging Service|config and AI security logs", "pan")],
        "edges": [("app", "tgw", "", "<flow"), ("agent", "tgw", "", "<flow"), ("tgw", "gwlb", "", "<flow"),
                  ("gwlb", "r1", "", "<flow"), ("gwlb", "r2", "", "<flow"), ("r1", "model", "", "flow"),
                  ("r2", "inet", "", "flow"), ("ent", "tgw", "", "<tunnel"), ("scm", "r2", "", "mgmt", (530, 328), (530, 130))],
    },
    "airs-api": {
        "title": "Prisma AIRS AI Runtime API",
        "caption": "The application calls the AI Runtime API (directly or through the Python SDK) before sending a prompt to the "
                   "model and again before returning the response: sync_scan for real-time paths, async_scan for batches and "
                   "large payloads. Verdicts, session metadata and transaction IDs flow to Strata Cloud Manager and Strata "
                   "Logging Service.",
        "h": 280,
        "nodes": [("user", 20, 60, 140, 44, "User", "ext"),
                  ("app", 220, 50, 200, 64, "Your AI app or agent|AI Runtime SDK", "ext"),
                  ("model", 560, 50, 180, 64, "LLM|any provider", "ext"),
                  ("api", 220, 196, 200, 56, "AI Runtime API|sync_scan / async_scan", "pan"),
                  ("scm", 500, 196, 240, 56, "SCM + Strata Logging Service|verdicts, transaction IDs", "pan")],
        "edges": [("user", "app", "prompt", "<flow"), ("app", "model", "allowed prompt", "<flow"),
                  ("app", "api", "scan prompt and response", "<flow"), ("api", "scm", "", "log")],
    },
    # ------------------------------------------------------------------ Cloud and SecOps
    "cortex-cloud": {
        "title": "Cortex Cloud data collection",
        "caption": "Cloud Scan deploys a dedicated outpost for each onboarded cloud provider and scans accounts, storage and "
                   "registries without agents. The Cortex Cloud agent adds runtime protection on the workloads that need it, "
                   "Cloud ASM scans the internet for exposed services, and code repositories feed application-security "
                   "findings. Everything lands in one data layer for posture, risk and compliance.",
        "h": 340,
        "zones": [(20, 20, 300, 300, "Your cloud accounts")],
        "nodes": [("wl", 40, 56, 260, 48, "VMs, containers, serverless|Cortex Cloud agent (runtime)", "pan"),
                  ("data", 40, 136, 260, 48, "Storage, databases, registries", "ext"),
                  ("iam", 40, 216, 260, 48, "Cloud APIs and IAM", "ext"),
                  ("asm", 380, 20, 170, 44, "Cloud ASM|internet scanning", "pan"),
                  ("out", 380, 176, 170, 56, "Cloud Scan outpost|one per cloud provider", "pan"),
                  ("code", 380, 270, 170, 48, "Code repos and CI/CD", "ext"),
                  ("t", 580, 60, 160, 72, "Cortex Cloud tenant|unified data layer", "pan")],
        "edges": [("wl", "t", "runtime telemetry", "flow"), ("out", "data", "agentless scans", "flow"), ("out", "iam", "", "flow"),
                  ("out", "t", "findings", "log"), ("asm", "t", "", "log"), ("code", "t", "", "log", (660, 294))],
    },
    "xdr": {
        "title": "Cortex XDR deployment",
        "caption": "Agents on workstations, servers, cloud VMs and mobile devices send telemetry to a regional Cortex XDR tenant "
                   "and receive policy from it. A Broker VM on premises can proxy agent traffic and collect syslog and "
                   "directory data. Firewall and Prisma Access logs arrive through Strata Logging Service, and third-party "
                   "logs through the Broker VM or APIs.",
        "h": 350,
        "zones": [(20, 20, 220, 210, "Endpoints")],
        "nodes": [("ws", 40, 50, 180, 44, "Windows / macOS / Linux|XDR agent", "pan"),
                  ("srv", 40, 110, 180, 44, "Servers and cloud VMs|XDR agent", "pan"),
                  ("mob", 40, 170, 180, 44, "iOS / Android|XDR agent", "pan"),
                  ("broker", 290, 190, 180, 52, "Broker VM|agent proxy, syslog, AD", "pan"),
                  ("t", 520, 50, 220, 64, "Cortex XDR tenant|regional: analytics, cases", "pan"),
                  ("sls", 520, 200, 220, 48, "NGFW / Prisma Access logs|via Strata Logging Service", "pan"),
                  ("third", 290, 290, 180, 44, "Third-party logs|syslog, files, APIs", "ext")],
        "edges": [("ws", "t", "telemetry + policy", "<flow"), ("srv", "t", "", "<flow"), ("mob", "t", "", "<flow"),
                  ("broker", "t", "", "<flow"), ("sls", "t", "", "log"), ("third", "broker", "", "log")],
    },
    "xsiam": {
        "title": "Cortex XSIAM data pipeline",
        "caption": "Endpoint agents, Palo Alto Networks network logs and API integrations stream straight into the tenant, and "
                   "on-premises sources come in through a Broker VM or XDR Collector. XSIAM parses and normalizes the data, runs "
                   "analytics and correlation rules, groups issues into cases, and runs playbooks to respond. The guides "
                   "recommend onboarding data sources in phases and choosing the best collection method for each.",
        "h": 340,
        "zones": [(480, 20, 260, 300, "Cortex XSIAM tenant")],
        "nodes": [("ep", 20, 30, 190, 44, "Endpoints|Cortex XDR agent", "pan"),
                  ("net", 20, 90, 190, 44, "NGFW, Prisma Access|via Strata Logging Service", "pan"),
                  ("cloud", 20, 150, 190, 44, "Cloud and SaaS|API collectors", "ext"),
                  ("idp", 20, 210, 190, 44, "Identity, email, apps|integrations", "ext"),
                  ("onp", 20, 276, 190, 44, "On-prem syslog / files", "ext"),
                  ("broker", 260, 240, 180, 52, "Broker VM / XDR Collector|on-prem collection", "pan"),
                  ("ing", 500, 50, 220, 40, "Ingest, parse, normalize", "pan"),
                  ("det", 500, 112, 220, 40, "Analytics + correlation rules", "pan"),
                  ("case", 500, 174, 220, 40, "Issues grouped into cases", "pan"),
                  ("auto", 500, 236, 220, 40, "Playbooks and response", "pan")],
        "edges": [("ep", "ing", "", "flow"), ("net", "ing", "", "flow"), ("cloud", "ing", "", "flow"), ("idp", "ing", "", "flow"),
                  ("onp", "broker", "", "log"), ("broker", "ing", "", "flow"), ("ing", "det", "", "flow"),
                  ("det", "case", "", "flow"), ("case", "auto", "", "flow")],
    },
    "agentix": {
        "title": "Automation with Cortex AgentiX (XSOAR)",
        "caption": "Alerts from any source become cases. Modular playbooks (triage and enrichment, investigation, containment, "
                   "remediation) act through integrations with ticketing, EDR, firewall and identity tools. An engine, a proxy "
                   "installed in a remote network, lets integrations reach tools that the cloud tenant can't reach directly.",
        "h": 320,
        "zones": [(430, 16, 310, 200, "Playbook (modular sub-playbooks)")],
        "nodes": [("src", 20, 40, 170, 48, "Alerts and incidents|SIEM, EDR, email, cloud", "ext"),
                  ("case", 230, 40, 160, 48, "Case", "pan"),
                  ("tri", 450, 46, 270, 32, "1. Triage and enrichment", "pan"),
                  ("inv", 450, 88, 270, 32, "2. Investigation", "pan"),
                  ("con", 450, 130, 270, 32, "3. Containment", "pan"),
                  ("rem", 450, 172, 270, 32, "4. Remediation and closure", "pan"),
                  ("int", 230, 170, 160, 52, "Integrations|ticketing, EDR, NGFW, IAM", "ext"),
                  ("eng", 20, 250, 220, 52, "Engine|proxy inside a remote network", "pan"),
                  ("onp", 300, 258, 200, 44, "Internal tools", "ext")],
        "edges": [("src", "case", "", "flow"), ("case", "tri", "", "flow"), ("con", "int", "actions", "<flow"),
                  ("eng", "onp", "", "<flow"), ("int", "eng", "", "<flow")],
    },
    # ------------------------------------------------------------------ Patterns
    "quantum-safe": {
        "title": "Quantum-safe security: deploy and protect",
        "caption": "Discover: the Quantum-Safe Security subscription reads the algorithms in each handshake, without decrypting, "
                   "and labels flows Vulnerable, Weak or PQC Secured. Deploy: upgrade firewall-to-firewall links first, using "
                   "hybrid post-quantum key exchange (ML-KEM) for dynamic tunnels and post-quantum preshared keys (PPKs) for "
                   "static, high-throughput ones. Protect: for legacy systems that can't do post-quantum cryptography, the NGFW "
                   "acts as a cipher translation proxy.",
        "h": 280,
        "nodes": [("a", 20, 30, 180, 52, "Site A NGFW|PAN-OS + QSS", "pan"),
                  ("b", 560, 30, 180, 52, "Site B NGFW", "pan"),
                  ("cl", 20, 180, 150, 48, "Clients", "ext"),
                  ("fw", 290, 172, 190, 64, "NGFW|cipher translation proxy", "pan"),
                  ("leg", 590, 180, 150, 48, "Legacy server|classical TLS only", "ext")],
        "edges": [("a", "b", "IPsec with ML-KEM hybrid key exchange or PPK", "<tunnel"),
                  ("cl", "fw", "quantum-safe TLS", "<tunnel"), ("fw", "leg", "classical TLS", "<flow")],
    },
    "private-5g": {
        "title": "Securing an on-premises private 5G network",
        "caption": "A 5G RAN NGFW on the N3 interface decapsulates GTP-U, so it can tie each flow to a subscriber (IMSI), device "
                   "(IMEI) or slice and apply per-SIM policy before traffic reaches the core. A 5G core NGFW on N6, between the "
                   "user plane function and external networks, secures what leaves the core. A 5G edge NGFW (not shown) can "
                   "protect local devices that sit behind 5G gateways.",
        "h": 360,
        "nodes": [("ue", 20, 40, 100, 48, "Devices|SIMs / eSIMs", "ext"), ("gnb", 150, 40, 100, 48, "gNB|radio", "ext"),
                  ("n3", 330, 32, 190, 64, "5G RAN NGFW (N3)|GTP-U inspection", "pan"),
                  ("upf", 330, 170, 190, 48, "UPF|5G core user plane", "ext"),
                  ("n6", 570, 162, 170, 64, "5G core NGFW (N6)", "pan"),
                  ("lan", 570, 290, 170, 48, "Enterprise LAN|and internet", "ext")],
        "edges": [("ue", "gnb", "", "flow"), ("gnb", "n3", "GTP-U", "<tunnel"), ("n3", "upf", "", "<tunnel"),
                  ("upf", "n6", "N6", "flow"), ("n6", "lan", "", "flow")],
    },
    "web-proxy": {
        "title": "On-premises PAN-OS web proxy",
        "caption": "The NGFW can act as a web proxy in explicit mode (clients use a PAC file or proxy setting, with Kerberos, SAML or "
                   "basic authentication) or transparent mode. Proxied traffic still gets inline Advanced URL Filtering, "
                   "Advanced Threat Prevention, DNS Security and WildFire. SCM manages it and SLS stores the logs.",
        "h": 250,
        "nodes": [("cl", 20, 56, 190, 52, "Clients|explicit (PAC) or transparent", "ext"),
                  ("fw", 280, 46, 210, 72, "NGFW web proxy|auth + inline security services", "pan"),
                  ("inet", 570, 60, 170, 44, "Internet", "ext"),
                  ("scm", 280, 180, 210, 44, "SCM + Strata Logging Service", "pan")],
        "edges": [("cl", "fw", "", "flow"), ("fw", "inet", "", "flow"), ("scm", "fw", "", "mgmt")],
    },
}

GA = "https://cortex-docs.paloaltonetworks.com/cortex-agentix/configure-cortex-agentix/engines/what-is-an-engine"

ARCH = {
    "ngfw-hardware": {
        "diagrams": ["ngfw-cluster"],
        "notes": [
            "<strong>Clustering vs. legacy HA:</strong> on fifth-generation hardware (PA-7500, and now PA-5500), NGFW clustering "
            "merges active/active and active/passive into one design. Earlier hardware keeps the classic active/passive or "
            "active/active HA pairs.",
            "Clustering needs PAN-OS and Panorama 11.1.9 or later (the guides' recommended release) and Panorama's cluster plugin "
            "2.0 or later. Panorama needs separate templates, template stacks and device groups for cluster members, because "
            "interface names gain the chassis node ID.",
            "Use MC-LAG to neighboring switches or routers so no single link or chassis is a failure point. PAN-OS allows up to 16 "
            "members in one MC-LAG and 32 MC-LAG AE interfaces per system.",
            "<strong>Branch:</strong> the branch guides pair an on-premises NGFW with Strata Cloud Manager and SD-WAN for small "
            "sites. The on-premises web-proxy, private 5G and quantum-safe designs also run on PA-Series; see the "
            "<a href=\"../reference-architectures.html\">reference architectures page</a>.",
        ],
        "guides": ["ngfw-clustering-design-guide", "ngfw-clustering-deployment-guide", "securing-branch-ons-security-design-guide",
                   "branch-network-security-overview-guide", "cisco-aci-reference-architecture-guide",
                   "securing-applications-vmware-vsphere-virtualized-data-center-design-guide",
                   "securing-internet-access-with-on-prem-pan-os-web-proxy", "sec-on-premises-private-5g-design",
                   "using-quantum-safe-security-ent-data-design-guide"],
    },
    "vm-series": {
        "diagrams": ["aws-centralized", "cloud-hub-dedicated"],
        "notes": [
            "<strong>AWS:</strong> choose <em>centralized</em> (transit gateway hub; inbound, outbound and VPC-to-VPC inspection) "
            "for many VPCs, or <em>isolated</em> (GWLB endpoints per VPC; inbound and outbound only) for self-contained apps. "
            "Traffic between resources in the same VPC can't be sent to a firewall, so put tiers that need inspection in "
            "separate VPCs.",
            "The transit gateway uses two route tables: <em>spokes</em> (default route to the security VPC only) and "
            "<em>security</em> (routes to everything). Mind the limit of 100 BGP prefixes per VPN attachment.",
            "<strong>Azure, Google Cloud, OCI:</strong> hub-and-spoke with a <em>dedicated-inbound</em> firewall set (recommended "
            "for production) or one <em>common</em> set (proof of concept or small scale). Google Cloud allows at most 25 "
            "peering connections per VPC network, so add private VPCs in the security project to grow.",
            "Bootstrap new instances so they license themselves and join SCM (folder) or Panorama (device group) automatically. "
            "With SCM, the management interface needs secure internet reachability; with Panorama, use a dedicated management "
            "VPC or VNet.",
            "<strong>Private cloud:</strong> the vSphere, NSX and Cisco ACI guides cover inserting VM-Series for east-west "
            "segmentation in virtualized data centers.",
        ],
        "guides": ["intelligent-architectures-aws-reference-architecture",
                   "securing-applications-in-aws-centralized-scm-deployment-guide",
                   "securing-applications-in-aws-isolated-scm-deployment-guide", "aws-transit-gateway-deployment-guide",
                   "azure-architecture-guide", "azure-strata-cm-deployment-guide", "securing-azure-vwan", "gcp-architecture-guide",
                   "gcp-strata-cm-deployment-guide", "securing-applications-oci-design", "oci-strata-cm-deployment",
                   "securing-applications-deployed-in-a-vmware-nsx-t-data-center-design-guide",
                   "securing-applications-vmware-vsphere-virtualized-data-center-design-guide", "public-cloud-security-overview"],
    },
    "cn-series": {
        "diagrams": ["k8s-container-fw"],
        "notes": [
            "The newest Kubernetes guides deliver the container firewall as part of Prisma AIRS (AI Runtime Security), using the "
            "same PAN-CNI plugin plus DaemonSet approach.",
            "Pick <strong>Dedicated Container Firewall</strong> when the cluster relies on active/standby stateful failover to "
            "keep existing connections; pick <strong>Combined Perimeter and Container Firewall</strong> when it relies on load "
            "balancers for inbound traffic.",
            "The reference application puts each microservice in its own namespace, so policy can treat each one as a separate "
            "segment.",
        ],
        "guides": ["sec-containerized-apps-prisma-airs-des", "sec-containerized-apps-prisma-airs-dedicated-dep",
                   "sec-containerized-apps-prisma-airs-combined-dep", "securing-containerized-applications-in-kubernetes-design-guide",
                   "securing-containerized-applications-in-kubernetes-deployment-guide"],
    },
    "cloud-ngfw": {
        "diagrams": ["cloudngfw-aws", "cloudngfw-azure"],
        "notes": [
            "<strong>AWS combined vs. centralized:</strong> combined inspects inbound traffic in each app VPC (less transit "
            "gateway traffic, and few changes for existing apps that have an internet gateway); centralized gives one entry "
            "point for all inbound traffic, which some compliance rules require.",
            "NGFW endpoints are per availability zone, can live in a different VPC or account from the firewall, and reach "
            "it over PrivateLink. You can also protect an isolated VPC with endpoints alone.",
            "<strong>Azure:</strong> choose the Virtual WAN design (routing intent) if the customer runs vWAN; otherwise use the "
            "hub VNet design with UDRs. The hub VNet needs at least a /25, with /26 public and private subnets.",
        ],
        "guides": ["cloud-ngfw-for-aws-design-guide", "cloud-ngfw-for-aws-deployment-guide",
                   "securing-apps-with-cloud-ngfw-for-azure-design-guide", "securing-apps-with-cloud-ngfw-for-azure-dep-guide-vnet",
                   "securing-apps-with-cloud-ngfw-for-azure-dep-guide-vwan"],
    },
    "panorama": {
        "diagrams": ["panorama"],
        "notes": [
            "In public cloud, deploy Panorama in its own management VPC or VNet, across availability zones, so one Panorama can "
            "manage firewalls in every account. There are deployment guides for AWS, Azure and Google Cloud.",
            "Panorama is required to configure NGFW clustering (cluster plugin 2.0 or later).",
        ],
        "guides": ["panorama-on-aws-deployment-guide", "panorama-on-azure-deployment-guide", "panorama-on-gcp-deployment-guide",
                   "ngfw-clustering-design-guide"],
    },
    "strata-cloud-manager": {
        "diagrams": ["mgmt-plane"],
        "notes": [
            "The newer reference architectures (AWS, Azure, Google Cloud, OCI, branch, SASE, AI Runtime) default to SCM, with "
            "Panorama as the alternative. VM-Series bootstrap data tells a new firewall which SCM folder to join.",
            "SCM also hosts Next-Gen Trust Security (certificate lifecycle) and the AI Runtime Security deployment workflow, "
            "which generates Terraform templates and Helm charts.",
        ],
        "guides": ["securing-applications-in-aws-centralized-scm-deployment-guide",
                   "securing-branch-ons-security-and-SCM-deployment-guide", "azure-strata-cm-deployment-guide",
                   "cert-lifecycle-mgmt-using-next-gen-trust-security"],
    },
    "strata-logging-service": {
        "diagrams": ["mgmt-plane"],
        "notes": [
            "In every SCM-based reference design, firewalls, Prisma Access, Prisma Browser and AI Runtime instances send logs "
            "to SLS over TLS, which then feeds SCM dashboards and Cortex.",
        ],
        "guides": ["securing-applications-oci-design", "sec-int-and-private-apps-pb-design"],
    },
    "device-security": {
        "diagrams": ["device-security"],
        "notes": [
            "Turn on Device-ID and logging on every sensor that sees device traffic: NGFWs, Prisma Access SPNs and Prisma "
            "SD-WAN IONs. The solution guide walks through checking each one.",
            "Where decryption is used, endpoints must trust the NGFW or Prisma Access root CA.",
        ],
        "guides": ["securing-iot"],
    },
    "enterprise-dlp": {
        "diagrams": ["dlp"],
        "notes": ["The solution guide applies the same data profiles to internet, SaaS and endpoint channels to reduce "
                  "data-exfiltration risk."],
        "guides": ["mitigating-data-risk-using-enterprise-dlp", "sec-data-endpoints-using-prisma-access-agent-solution-guide"],
    },
    "saas-security": {
        "diagrams": [],
        "notes": ["Reference designs cover Next-Generation CASB for SaaS (inline plus API) and a Microsoft 365-specific design."],
        "guides": ["securing-saas-with-casb", "sase-for-securing-microsoft-365-solution-guide"],
    },
    "advanced-url-filtering": {
        "diagrams": [],
        "notes": ["The Secure Internet Policy Design and SSL forward-proxy decryption guides give a layered internet policy that "
                  "combines URL categories, decryption and threat profiles."],
        "guides": ["secure-internet-policy-design", "enhanced-internet-security-ssl-forward-proxy-decryption"],
    },
    "advanced-threat-prevention": {
        "diagrams": [],
        "notes": ["<strong>Frontier Virtual Patching</strong> (NGFWs with Advanced Threat Prevention) blocks exploits for "
                  "vulnerabilities that Palo Alto Networks found or that vendor partners shared before public disclosure, "
                  "without revealing the flaw. It buys time to test and deploy the real patch; it doesn't replace patching."],
        "guides": ["protect-systems-frontier-virtual-patching-solution", "enhanced-internet-security-ssl-forward-proxy-decryption"],
    },
    "next-gen-trust-security": {
        "diagrams": ["ngts"],
        "notes": [
            "The solution guide deploys NGTS for a hybrid cloud with agent-based discovery on Kubernetes and four ACME servers "
            "(public and private CA options), giving each site its own automated issuance path.",
        ],
        "guides": ["cert-lifecycle-mgmt-using-next-gen-trust-security"],
    },
    "prisma-access": {
        "diagrams": ["prisma-access"],
        "notes": [
            "<strong>Service connection or ZTNA Connector?</strong> Use a service connection when apps must start connections "
            "to users or branches (two-way traffic), or when routing should do the work. Use ZTNA Connector for automated, "
            "app-by-app access. They can coexist, but check for asymmetric routing (especially with hot-potato routing).",
            "Each ZTNA Connector VM supports up to 2 Gbps, and a connector group holds up to 4 connectors. ZTNA Connector "
            "doesn't support dynamic-port apps (FTP active mode, VoIP) or server-initiated traffic.",
            "Prisma Access can also connect to AWS, Azure and Google Cloud directly, through service connections that terminate "
            "on a transit gateway or the cloud's VPN service.",
            "Branch and remote-site internet can use remote networks (IPsec) or explicit proxy, including in networks with no "
            "default route.",
        ],
        "guides": ["sec-private-app-access-mobile-users-overview", "sec-private-app-access-using-service-connections-design-guide",
                   "sec-private-app-access-with-ztna-connector-design-guide", "sase-sec-int-mobile-users-overview",
                   "sase-segmentation-solution-guide", "sec-apps-aws-using-service-connections",
                   "sec-int-remote-users-explicit-proxy", "securing-internet-access-using-explicit-proxy-no-default-route",
                   "identity-for-sase", "sase-for-securing-ai-apps-solution-guide"],
    },
    "globalprotect": {
        "diagrams": ["mobile-user-modes"],
        "notes": [
            "Tunnel mode (GlobalProtect app) and explicit proxy (PAC file) each have their own design and deployment guide. The "
            "choice usually comes down to whether the device can run an agent and whether non-web traffic needs protecting.",
            "PAC files must be reachable without going through the proxy. WPAD can't verify PAC file integrity, which is a "
            "risk on public networks.",
            "Prisma Access Agent extends mobile-user security to the endpoint, adding always-on protection and endpoint "
            "data controls.",
        ],
        "guides": ["sase-sec-int-mobile-users-tm-design", "sase-sec-int-mobile-users-tm-deployment",
                   "sase-sec-int-mobile-users-ep-design", "sase-sec-int-mobile-users-ep-deployment",
                   "sec-data-endpoints-using-prisma-access-agent-solution-guide"],
    },
    "prisma-sd-wan": {
        "diagrams": ["sdwan"],
        "notes": [
            "Site types: <em>basic branch</em>, <em>branch gateway</em> (a spoke that also acts as a regional hub), and the "
            "<em>data center</em> with an ION cluster sized for aggregate branch traffic.",
            "Remote-network connections to Prisma Access are Layer 3 routed IPsec. With ECMP links on a remote-network SPN, no "
            "other remote networks share that SPN.",
            "Separate solution guides extend Prisma SD-WAN into AWS and Azure for private app access.",
        ],
        "guides": ["sec-enterprise-connectivity-prisma-sdwan-design", "sec-enterprise-connectivity-prisma-sdwan-deployment",
                   "extending-sdwan-into-aws-for-private-apps-solution-guide",
                   "extending-sdwan-into-azure-for-private-apps-solution-guide", "branch-network-security-architecture-guide"],
    },
    "prisma-browser": {
        "diagrams": ["prisma-browser"],
        "notes": [
            "Two reference designs: <em>Prisma Browser alone</em> (in-browser controls plus the Prisma Browser Connector for "
            "private apps) and <em>Prisma Browser with Prisma Access</em> (adds full SASE inspection).",
            "Deploy the connector as a redundant pair. It also covers non-web private apps.",
        ],
        "guides": ["sec-int-and-private-apps-pb-design", "sec-int-and-private-apps-pb-deployment",
                   "sec-int-and-private-apps-pb-prisma-access-design", "sec-int-and-private-apps-pb-prisma-access-deployment"],
    },
    "adem": {
        "diagrams": ["adem"],
        "notes": ["The AI-powered ADEM solution guide covers enabling tests for mobile users and remote sites and using the AI "
                  "root-cause views."],
        "guides": ["ai-powered-adem"],
    },
    "prisma-airs": {
        "diagrams": ["airs-network", "airs-api"],
        "notes": [
            "<strong>Network intercept (AI Runtime Firewall)</strong> needs no code changes; it works where AI traffic crosses a "
            "network you control. <strong>API intercept</strong> is for apps you build, and it also covers serverless or SaaS "
            "hosting where you can't place a firewall.",
            "In AWS the guides deploy everything in one account: a security VPC with GWLB, an Auto Scaling group of two "
            "instances (one per zone) with TCP 443 health checks, and SCM's deployment workflow generating Terraform and Helm.",
            "API intercept: use a consistent application name and the <code>tr_id</code> field so scans are easy to filter in "
            "SCM, and handle the SDK's exception types so a scan failure doesn't break the app.",
        ],
        "guides": ["securing-generative-ai-overview", "securing-gen-ai-apps-in-aws-design-guide",
                   "securing-gen-ai-apps-in-azure-design-guide", "gcp-ai-runtime-security-design-guide",
                   "sec-ai-apps-ai-runtime-api-design", "sec-containerized-apps-prisma-airs-des"],
    },
    "ai-access-security": {
        "diagrams": [],
        "notes": ["The Securing Access to GenAI Applications guide applies AI Access Security through Prisma Access and NGFWs to "
                  "control which GenAI apps employees use and what data they send."],
        "guides": ["sase-for-securing-ai-apps-solution-guide"],
    },
    "cortex-cloud": {
        "diagrams": ["cortex-cloud"],
        "notes": [
            "Cloud Scan is the default and recommended scan method. It deploys a dedicated outpost per cloud provider for the "
            "tenant, and the outpost makes the provider API calls.",
            "After onboarding the first accounts, give other teams scoped access to scan results and the asset inventory.",
        ],
        "guides": ["visibility-risk-mgmt-compliance-using-cortex-cloud-design-guide",
                   "cloud-native-application-protection-platform-design-guide"],
    },
    "cortex-xdr": {
        "diagrams": ["xdr"],
        "notes": [
            "Activating a tenant needs a Customer Support Portal Super User and the license serial number.",
            "Turn on agent certificate enforcement, and use restrictions profiles (for example, blocking executables on "
            "removable media) to shrink the attack surface.",
            "If agents use a Broker VM as a proxy, allow direct access as a fallback.",
        ],
        "guides": ["securing-endpoints-using-xdr-design-guide", "security-operations-platform-overview"],
    },
    "cortex-xsiam": {
        "diagrams": ["xsiam"],
        "notes": [
            "Transform in phases: onboard data sources and pick the best collection method for each, then build detection and "
            "automation. There is also a QRadar-migration edition of the design guide.",
            "Use the onboarding tool for direct connectors, and the XDR Collector for custom collection from servers.",
        ],
        "guides": ["ai-driven-security-operations-with-cortex-xsiam-design-guide", "transforming-secops-using-xsiam-design-guide",
                   "transforming-secops-using-xsiam-qradar-design-guide", "security-operations-platform-overview"],
    },
    "cortex-agentix": {
        "diagrams": ["agentix"],
        "notes": [
            "Build modular playbooks instead of one large one. The Accelerating Incident Response guide lays out a layered "
            "playbook design.",
            "Install an engine wherever integrations need to reach tools inside a private network.",
        ],
        "guides": ["acc-incident-response-using-cortex", "cortex-xsoar-concepts-guide"],
        "sources": [("Cortex AgentiX: What is an engine?", GA)],
    },
}

PATTERNS = [
    ("prisma-access", "", ["sec-private-app-access-mobile-users-overview", "sase-sec-int-mobile-users-overview"]),
    ("mgmt-plane", "", []),
    ("quantum-safe", "", ["using-quantum-safe-security-ent-data-design-guide",
                          "using-quantum-safe-security-ent-data-deployment-guide"]),
    ("private-5g", "", ["sec-on-premises-private-5g-design"]),
    ("web-proxy", "", ["securing-internet-access-with-on-prem-pan-os-web-proxy"]),
]
