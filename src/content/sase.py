D = "https://docs.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "prisma-access", "cat": "sase",
        "name": "Prisma Access",
        "tagline": "The NGFW security stack delivered as a cloud service for mobile users, branches and private apps (SSE/SASE).",
        "chips": ["SSE / SASE", "SWG + ZTNA + FWaaS"],
        "summary": """<p>Prisma Access delivers the same security that runs on the NGFW as a globally distributed cloud service.
<strong>Mobile users</strong> connect with the GlobalProtect app, the Prisma Access Agent, or an explicit proxy;
<strong>remote networks</strong> (branches) connect over IPsec from any router or SD-WAN device; and <strong>service connections</strong>
or ZTNA connectors link the cloud to data centers and private apps. Every connection gets App-ID, threat prevention, URL filtering,
DNS security and DLP, without hardware at the branch.</p>""",
        "capabilities": [
            "Secure Web Gateway (internet access), ZTNA (private apps) and firewall-as-a-service in one platform.",
            "Advanced URL Filtering included; ATP, WildFire and DNS Security per edition; ATP Plus as an add-on.",
            "Add-ons: Remote Browser Isolation, Colo-Connect, Interconnect, Private App Access, Secure Agentless Access, AI Access Security, Data Security.",
            "Managed by Strata Cloud Manager or by Panorama with the Cloud Services plugin.",
        ],
        "analogy": """<p>Instead of building a security checkpoint at every branch and in every employee's home, Prisma Access is a
<strong>network of airport security lanes around the world</strong>. Everyone, wherever they are, goes through the nearest lane, and
every lane runs the same screening rules. The branches only need a road (IPsec tunnel) to the nearest airport.</p>
<p class="map">Lanes = compute locations · travelers = mobile users · bus routes = remote-network tunnels · private terminal = service connection to the data center.</p>""",
        "design": [
            "Choose <strong>compute locations</strong> close to users and branches. For remote networks, bandwidth is allocated per compute location from the licensed pool.",
            "Plan the <strong>infrastructure IP subnet</strong>, the mobile-user IP pools, and routing between service connections and data centers early. Overlaps are the common deployment blocker.",
            "Pick the connection method per user population: GlobalProtect or Prisma Access Agent for full-tunnel managed devices, explicit proxy for web-only, <a href=\"prisma-browser.html\">Prisma Browser</a> for unmanaged devices.",
            "Decide the management plane first: Strata Cloud Manager (the modern default) or Panorama (Cloud Services plugin). Switching later is a project.",
            "Add <a href=\"prisma-sd-wan.html\">Prisma SD-WAN</a> at branches for path selection and simplified onboarding, and <a href=\"adem.html\">ADEM</a> for end-to-end experience monitoring.",
        ],
        "license_model": "Units: 1 mobile user or 1 Mbps of remote-network bandwidth, in editions (SWG, ZTNA, Enterprise) and tiers (Core, Pro, Platinum), plus add-ons.",
        "license_table": {
            "head": ["Edition", "Secures", "Tier choices"],
            "rows": [
                ["Secure Web Gateway", "Internet and SaaS access", "Prisma Access Core"],
                ["ZTNA", "Private applications", "Prisma Access Core"],
                ["Enterprise", "All applications (internet, SaaS and private)", "Prisma Access Core, Pro or Platinum"],
            ],
            "caption": "Prisma Pro bundles, for example, Prisma Access with AI Access Security, Enterprise DLP, SaaS Security Inline, SSPM, ADEM and Strata Cloud Manager Pro. The Prisma Access Licensing Guide has the full feature matrix.",
        },
        "licensing": [
            "<strong>Units:</strong> one mobile user (GlobalProtect, explicit proxy, or both; Clientless VPN users count too) or 1 Mbps for remote networks.",
            "<strong>Mobile-user enforcement:</strong> not strictly policed, but unique users over the last 30 days are tracked, and continued overage can lead to stricter enforcement.",
            "<strong>Required alongside:</strong> Strata Logging Service, and either Strata Cloud Manager (Essentials is free; Pro is an add-on) or a Panorama with valid support. For Panorama-managed Prisma Access, the auth code is tied to the Panorama serial number.",
            "<strong>Expiration:</strong> service and logging continue for 15 days without config changes; instances shut down at day 15 and tenants are deleted at day 30.",
            "Multi-tenant deployments need a minimum of 200 units (users or Mbps) per tenant.",
            "Features outside your edition are removed from configuration and not enforced until the license supports them.",
            "<strong>Cloud Identity Engine</strong> (directory sync) is free and needs no license.",
            "<strong>Add-ons:</strong> infrastructure (Colo-Connect, Interconnect, Private App Access, Secure Agentless Access), ATP Plus, data security (AI Access Security, Data Security, Enterprise/Endpoint/Email DLP, CASB bundle, SaaS Security Inline, SSPM), experience (App Acceleration, ADEM, SCM Pro), and others (App Security, Bring Your Own IP, Device Security, Excess Data Transfer, Remote Browser Isolation, Traffic Replication), plus Prisma Browser Core and Pro.",
        ],
        "related": ["prisma-sd-wan", "prisma-browser", "globalprotect", "adem", "strata-cloud-manager", "enterprise-dlp"],
        "sources": [
            ("Your Prisma Access License", D + "prisma-access/activation-and-onboarding/your-prisma-access-license"),
            ("AI Access Security Licenses (Prisma Core / Pro contents)", D + "ai-access-security/activation-and-onboarding/ai-access-security-licenses"),
            ("Your GlobalProtect License (Prisma Access)", D + "globalprotect/activation-and-onboarding/your-globalprotect-license"),
        ],
    },
    {
        "slug": "prisma-sd-wan", "cat": "sase",
        "name": "Prisma SD-WAN",
        "tagline": "App-defined SD-WAN on ION appliances: path selection by application, with cloud management and Prisma Access integration.",
        "chips": ["SD-WAN", "ION devices"],
        "summary": """<p>Prisma SD-WAN (formerly CloudGenix) replaces branch routers with <strong>ION</strong> devices (physical or virtual)
that steer each application over the best WAN path (MPLS, broadband or LTE/5G) based on measured performance. It makes routing
decisions per application and session, not per packet or subnet. A zone-based firewall is built in, and it integrates natively with
<a href="prisma-access.html">Prisma Access</a> for cloud security, making a single-vendor SASE.</p>""",
        "capabilities": [
            "Application-defined path selection and performance policies.",
            "Zero-touch provisioning and cloud management in Strata Cloud Manager.",
            "Zone-based firewall (ZBFW); add-ons for WAN Clarity Reporting (AIOps reports) and Clarity Network DVR (data retention beyond 7 days).",
        ],
        "analogy": """<p>Prisma SD-WAN is a <strong>GPS with live traffic for every application</strong>. Video calls get rerouted off the congested
highway onto the clear back road the moment a jam starts, while bulk file transfers stay on the cheap road. Prisma Access is the
security checkpoint the GPS routes everyone through.</p>""",
        "design": [
            "Size each ION device by the branch's WAN bandwidth (ingress plus egress) and interface needs, using the ION specifications datasheet.",
            "Decide on HA per site, because it changes which license model is cheapest.",
            "Pick <strong>one</strong> branch license model for the whole tenant. Mixing models isn't allowed, so do it during initial sizing.",
            "Data center ION devices need DC-mode-capable models and a DC subscription.",
        ],
        "license_model": "A subscription per ION device (data center or branch). Branch subscriptions can be per device, per site, or aggregate bandwidth; terms run 1–5 years.",
        "license_table": {
            "head": ["Branch model", "How it counts", "Tiers / rules", "Best for"],
            "rows": [
                ["Per device", "One license per ION device; each HA device is licensed separately", "S up to 25 Mbps, M up to 250 Mbps, L up to 2,500 Mbps; ZBFW included", "Mostly one device per site"],
                ["Per site", "One license shared by all ION devices at a site", "Same S/M/L tiers, measured across the site", "Many HA or multi-device sites"],
                ["Aggregate bandwidth", "A pool of Mbps shared across all branches, HA included", "Includes ZBFW, WAN Clarity Reporting and DVR; average must be at least 10 Mbps per device", "Customers with accurate bandwidth data"],
            ],
            "caption": "Bandwidth tiers are maximum ingress plus egress through the device.",
        },
        "licensing": [
            "Every ION device needs a subscription (minimum 1 year, maximum 5 years).",
            "With per-device licensing, the WAN Clarity Reporting and Clarity Network DVR add-ons are enabled tenant-wide, so they must be bought for <em>every</em> branch device.",
        ],
        "related": ["prisma-access", "adem", "strata-cloud-manager"],
        "sources": [
            ("Your Prisma SD-WAN License", D + "prisma-sd-wan/activation-and-onboarding/your-prisma-sd-wan-license"),
        ],
    },
    {
        "slug": "prisma-browser", "cat": "sase",
        "name": "Prisma Browser",
        "tagline": "A secure enterprise browser (Prisma Access Browser) that puts SASE controls inside a Chromium browser, for managed and unmanaged devices.",
        "chips": ["Enterprise browser", "BYOD / contractors"],
        "summary": """<p>Prisma Browser (full name: Prisma Access Secure Enterprise Browser) is a Chromium-based browser with security built in.
It looks and works like Chrome but enforces enterprise policy itself: access control, data controls (copy/paste, download,
print, screenshot), phishing and malware protection. It extends SASE protection to devices the company doesn't own or can't put
an agent on.</p>""",
        "capabilities": [
            "Third-party and contractor access to SaaS and private web apps from unmanaged devices.",
            "BYOD access, and temporary access during mergers or agent rollouts.",
            "Extra data protection on managed devices for highly sensitive work.",
            "Includes the AI Access Security dashboard for GenAI use in the browser.",
        ],
        "analogy": """<p>Instead of inspecting a contractor's whole house (their laptop), you hand them a <strong>secure company briefcase</strong> to
carry your documents in. Inside the briefcase your rules apply: nothing gets photocopied, taken out, or left on the train, whatever
the rest of their house looks like.</p>""",
        "design": [
            "Lead with it for the unmanaged-device and third-party use cases; it complements, not replaces, the agent on managed devices.",
            "Decide cloud-managed (Strata Cloud Manager) or Panorama-managed, because license activation differs.",
            "Combine it with Prisma Access for private-app access and full inspection of traffic.",
        ],
        "license_model": "A standalone Prisma Browser license, or included in Prisma Access bundles (cloud-managed or Panorama-managed).",
        "licensing": [
            "The <strong>Standalone</strong> license includes AI Access Security for the browser by default.",
            "Browser licenses cover AI Access Security only in the browser. For network-wide GenAI control, buy AI Access Security or CASB-X separately.",
            "Bundle activation paths exist for Prisma Access customers.",
            "As a Prisma Access add-on it comes in <strong>Prisma Browser Core</strong> and <strong>Prisma Browser Pro</strong>.",
            "Browser units can be split across several Prisma Access tenants, the same way mobile-user units are allocated.",
        ],
        "related": ["prisma-access", "ai-access-security", "adem"],
        "sources": [
            ("Overview: What is the Prisma Browser?", D + "prisma-browser/getting-started/prisma-browser-overview"),
            ("Activate Standalone Prisma Browser License", D + "prisma-browser/activation-and-onboarding/activate-standalone-prisma-browser-license"),
            ("AI Access Security Licenses", D + "ai-access-security/activation-and-onboarding/ai-access-security-licenses"),
            ("Your Prisma Access License (add-ons)", D + "prisma-access/activation-and-onboarding/your-prisma-access-license"),
            ("Activate Standalone Prisma Browser License", D + "prisma-browser/activation-and-onboarding/activate-standalone-prisma-browser-license"),
        ],
    },
    {
        "slug": "globalprotect", "cat": "sase",
        "name": "GlobalProtect",
        "tagline": "Remote access VPN and endpoint posture, on the NGFW or as the client for Prisma Access.",
        "chips": ["Remote access", "HIP posture"],
        "summary": """<p>GlobalProtect is the remote-access solution. An app on the endpoint connects to a <strong>portal</strong> (which hands out
configuration) and then to the best <strong>gateway</strong>: a firewall, or Prisma Access in the cloud. Because traffic arrives at a
Palo Alto Networks firewall, remote users get the same App-ID and threat-prevention policy as users in the office. The Host
Information Profile (HIP) lets policy check device posture such as disk encryption, patch level and EDR status.</p>""",
        "capabilities": [
            "Always-on or on-demand VPN, with internal and external gateways.",
            "HIP checks for device posture in security policy.",
            "Clients for Windows, macOS, Linux, iOS, Android and IoT devices; Clientless VPN for browser access.",
            "It's the agent for Prisma Access mobile users.",
        ],
        "analogy": """<p>GlobalProtect is a <strong>private tunnel from each employee's laptop back to a company checkpoint</strong>, plus a
<strong>health check at the tunnel entrance</strong> (HIP). Devices with an expired vaccination record, such as missing patches, get
sent to the side room.</p>""",
        "design": [
            "Size firewall gateways for the number of concurrent tunnels and their IPsec/SSL throughput, using the model's datasheet.",
            "Use internal gateways to apply User-ID and HIP policy to users in the office too.",
            "At large scale, or for a global workforce, consider moving the gateways to <a href=\"prisma-access.html\">Prisma Access</a>.",
        ],
        "license_model": "Basic remote-access VPN on the NGFW needs no license. A per-firewall gateway license (now the Prisma Agent license, which covers the GlobalProtect app too) unlocks advanced features. With Prisma Access it's covered by the mobile-user license.",
        "licensing": [
            "<strong>No license needed</strong> for basic remote-access VPN through one or several internal or external gateways.",
            "<strong>GlobalProtect subscription</strong> (on each gateway firewall) needed for: HIP checks and their content updates; mobile, Linux and IoT endpoint apps; IPv6; split tunnels by domain, application process or video-streaming app; quarantining compromised devices; matching managed devices by serial number; FQDN exclusions in enforced connections.",
            "Clientless VPN needs a gateway license on the hosting firewall plus the Clientless VPN dynamic updates. HIP redistribution agents and collectors need gateway licenses too (Panorama excepted).",
            "<strong>Prisma Access:</strong> covered by the Prisma Access mobile-user license plus Strata Logging Service.",
            "<strong>Prisma Agent license for NGFW</strong> replaces the GlobalProtect gateway license and covers both the GlobalProtect app and Prisma Agent. Get it as per-platform SKUs (PAN-&lt;model&gt;-PAA, HA-pair and renewal variants; 1, 3 or 5 years), through an ELA at no extra cost, or with Software NGFW credits.",
            "Install identical licenses on both HA peers. Session capacity still depends on the firewall model. Evaluations run up to 90 days, and lab and NFR licenses include it. Buying it also gives you Strata Cloud Manager Essentials.",
        ],
        "related": ["prisma-access", "ngfw-hardware", "adem"],
        "sources": [
            ("Your GlobalProtect License", D + "globalprotect/activation-and-onboarding/your-globalprotect-license"),
            ("Your Prisma Agent License for NGFW Deployments", D + "prisma-agent/administration/license-and-activation/ngfw-support-for-prisma-agent/your-prisma-agent-license-for-ngfw-deployments"),
        ],
    },
    {
        "slug": "adem", "cat": "sase",
        "name": "Autonomous DEM (ADEM)",
        "tagline": "Digital experience monitoring: find out whether a slow app is the user's Wi-Fi, their ISP, Prisma Access or the app itself.",
        "chips": ["DEM", "Observability"],
        "summary": """<p>Autonomous Digital Experience Management (ADEM) measures the experience of users and branch sites end to end. It runs
synthetic tests from endpoints and remote sites, and real-user monitoring from the browser, then breaks each journey into
segments (device, Wi-Fi, local network, ISP, Prisma Access, application) so the help desk can see where the problem is.
AI-Powered ADEM adds predictive analytics, incidents and Access Analyzer.</p>""",
        "capabilities": [
            "Synthetic application tests from mobile users (GlobalProtect 5.2.11+ on Windows and macOS) and from Prisma SD-WAN remote sites.",
            "Browser-based real-user monitoring (RUM).",
            "Segment-by-segment root cause, plus AI-powered predictive analytics and Access Analyzer.",
        ],
        "analogy": """<p>ADEM is a <strong>courier service that sends test parcels along every delivery route, every few minutes</strong>, timing
each leg of the trip. When a customer complains that their delivery is late, you can see instantly that it got stuck at their front
door (Wi-Fi), not at your warehouse.</p>""",
        "design": [
            "Keep to about 10 synthetic application tests per mobile user or remote site for best performance.",
            "ADEM for remote networks needs Prisma SD-WAN devices and aggregate bandwidth enabled on Prisma Access.",
        ],
        "license_model": "Included with Strata Cloud Manager Pro (for Prisma Access bought from October 2024). Older Prisma Access customers buy AI-Powered ADEM or ADEM Observability add-ons.",
        "licensing": [
            "<strong>SCM Pro</strong> is the current way to get AI-Powered ADEM.",
            "Prisma Access licenses from before October 2024 can still add <strong>AI-Powered ADEM</strong>. It must cover the whole Prisma Access base, matching the mobile-user and remote-network counts, not just part of the tenant.",
            "<strong>ADEM Observability</strong> (legacy add-on): separate Mobile User and Remote Site licenses.",
            "The standalone AI-Powered ADEM SKU reached end-of-sale on May 8, 2025, with migration to SCM licensing.",
            "After you add an ADEM license, allow up to 6 hours for the ADEM pages to appear.",
        ],
        "related": ["strata-cloud-manager", "prisma-access", "prisma-sd-wan"],
        "sources": [
            ("ADEM Licensing", D + "autonomous-dem/administration/autonomous-dem/adem-licensing"),
            ("Strata Cloud Manager Licenses", D + "strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support"),
        ],
    },
]
