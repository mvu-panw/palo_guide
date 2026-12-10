C = "https://cortex-docs.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "cortex-xdr", "cat": "security-operations",
        "name": "Cortex XDR",
        "tagline": "Prevention-first endpoint protection plus extended detection and response, using one agent and one data lake.",
        "chips": ["EPP + EDR + XDR", "Per endpoint"],
        "summary": """<p>Cortex XDR puts one lightweight agent on Windows, macOS, Linux and cloud workloads (including Kubernetes). The agent
<strong>prevents</strong> attacks with behavioral threat protection, ML malware analysis (20,000+ file characteristics) and exploit
prevention. Its telemetry goes to the Cortex data lake, where it's stitched together with network, cloud, identity and email data
to <strong>detect</strong> what prevention missed. Thousands of alerts are grouped into a few scored <strong>cases</strong>, and
the analyst can <strong>respond</strong> through Live Terminal, playbooks, AI agents or Unit 42 MDR.</p>""",
        "capabilities": [
            "Behavioral threat protection, ML anti-malware and exploit prevention, plus device control, host firewall and disk-encryption management.",
            "100% technique-level detection in MITRE ATT&amp;CK Round 6, with no configuration changes (vendor claim).",
            "Case grouping with risk scoring (cuts triage by up to 98%); the Cortex Agentic Assistant for AI-driven triage and response.",
            "75+ integrations, Live Terminal, 100+ playbooks and quick actions (Pro).",
            "Agent types: Standard (full XDR), Cloud Optimized (lightweight eBPF sensor for Linux and Kubernetes), Targeted (Agentic Endpoint Security).",
        ],
        "analogy": """<p>Traditional antivirus is a <strong>bouncer with a list of banned faces</strong>. Cortex XDR is a bouncer who also watches
behavior, plus <strong>CCTV in every room recording to one control room</strong> (the data lake), where software pieces the footage
together into one story per incident, so the night manager reads three incident reports, not 3,000 motion alerts.</p>""",
        "design": [
            "Count endpoints by <em>where they run</em>: on-premises physical and non-container VMs are Pro EP; cloud VMs and <em>any</em> container are EP Cloud.",
            "Choose the agent type per workload: Standard for full XDR, Cloud Optimized for lightweight Linux and Kubernetes coverage, Targeted for AES only.",
            "Plan data retention: ingested data is kept 31 days, and cases, issues and query data 186 days by default.",
            "Third-party log ingestion and SIEM-style use cases point toward <a href=\"cortex-xsiam.html\">XSIAM</a>. The same agent and data carry over, so there's nothing to rip and replace.",
        ],
        "license_model": "Per endpoint or host: XDR Prevent, XDR Pro (Pro EP for on-premises, EP Cloud for cloud and containers), or XDR ONE (Pro plus AES). Add-ons are sold separately.",
        "license_table": {
            "head": ["Variant", "Use it for", "Notes"],
            "rows": [
                ["XDR Prevent", "Prevention (NGAV) plus endpoint controls", "Falls back to this policy when Pro seats run out"],
                ["XDR Pro EP", "On-premises physical hosts and non-container VMs (ESXi, Hyper-V)", "Full detection, response, cases, Agentic Assistant"],
                ["XDR EP Cloud", "Cloud VMs (EC2, Azure VM, GCE) and all containers", "Containers always count as EP Cloud, even on premises"],
                ["XDR ONE", "Everything in Pro, plus Agentic Endpoint Security", "Can't be bought with Flex Credits"],
            ],
        },
        "licensing": [
            "<strong>Enforcement:</strong> Pro features are capped at the number of licensed agents. Beyond that, extra agents get a Prevent policy after a 14-day grace period.",
            "<strong>License return:</strong> standard and mobile endpoints release their license after 30 days offline and are removed after 186 days. Non-persistent VDI releases it at log-off.",
            "<strong>Expiration:</strong> 48 hours of tenant access, then endpoints stay protected and data is kept for 31 days before the tenant is decommissioned.",
            "<strong>Add-ons:</strong> Cloud Runtime Security, ITDR, Advanced Email Security, Host Insights, Forensics, Endpoint DLP, Exposure Management, ASM, XTH data, Managed Threat Hunting and MDR; capacity add-ons for retention and event forwarding.",
            "30-day trials of most add-ons are available from <em>Settings → Cortex License</em>.",
            "<strong>Cheat sheet:</strong> <a href=\"../assets/docs/cortex-xdr-api-cheatsheet.pdf\">Cortex XDR API and integrations cheat sheet (PDF)</a> covering license variants, API keys and authentication, XQL quotas, integration recipes, forwarding and every documented API endpoint.",
            "<strong>Agent types follow the license:</strong> Standard works with every variant; Cloud Optimized needs XDR Pro, XDR ONE or Cloud Runtime Security; Targeted needs AES or XDR ONE, and AD security posture on Windows Targeted agents also needs ITDR.",
            "More security add-ons on the current license page: Data Collection, Cloud Posture Management, Application Security, Extended Threat Intelligence (XTI) and Extended Compute Units.",
        ],
        "related": ["cortex-xsiam", "cortex-aes", "cortex-exposure-management", "unit42-managed-services"],
        "sources": [
            ("Cortex XDR license plan", C + "cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan"),
            ("Data retention in Cortex XDR", C + "cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan/data-retention-in-cortex-xdr"),
            ("Cortex XDR datasheet", None),
        ],
    },
    {
        "slug": "cortex-xsiam", "cat": "security-operations",
        "name": "Cortex XSIAM",
        "tagline": "The AI-driven SOC platform: SIEM, SOAR, XDR, cloud, identity and exposure management on one data lake.",
        "chips": ["SOC platform", "SIEM replacement", "GB/day + endpoints"],
        "summary": """<p>Cortex XSIAM replaces the stack of separate SOC tools (SIEM, SOAR, EDR/XDR, UEBA, TIP, attack surface management) with one
platform built on one data lake. It ingests from 1,100+ integrations, normalizes and stitches the data together, runs 13,300+
detectors (2,900 of them ML models), groups alerts into scored cases, and resolves as much as possible automatically with
playbooks and AI agents. That way analysts work on a handful of real incidents, not thousands of alerts.</p>""",
        "capabilities": [
            "SIEM, SOAR, XDR/EDR, CDR, NDR, ITDR, exposure management, email security, ASM and threat intel management.",
            "1,300+ out-of-the-box playbooks; agentic playbooks with LLM tasks; the Cortex Agentic Assistant built on AgentiX.",
            "Federated search beyond the data lake; Chronosphere telemetry pipeline integration for routing and retention control.",
            "Customer results (vendor-reported): CBTS 13-second median time to resolution; a Fortune 500 bank cut 19,000+ issues to 17 cases; 244% ROI in a Forrester TEI study.",
            "Managed XSIAM from Unit 42 for teams without SOC capacity.",
        ],
        "analogy": """<p>A traditional SOC is <strong>a dozen security guards, each watching a different set of monitors and writing in a different
logbook</strong>. XSIAM is <strong>one control room with every camera feed, one logbook, and a team of robot assistants</strong> who
investigate the routine alarms themselves and only wake the humans for the break-ins.</p>""",
        "design": [
            "Size <strong>daily ingestion</strong> (GB/day) for the Analytics tier, with a 100 GB/day minimum. Send high-volume, low-value logs to the cheaper Data Lake tier (minimum 50 GB/day) or filter them with Data Pipeline.",
            "Count endpoints (1:1 agents) and cloud workloads separately; the pools can't borrow from each other.",
            "Plan retention beyond the defaults (31 days of ingested data, 186 days of cases and issues) and compute units if analysts will hunt in cold storage (1 CU per 35 GB queried).",
            "Pick the tier from the customer's scope: SIEM modernization only (NG-SIEM), plus endpoints (Enterprise), or plus cloud and threat intel (Premium).",
        ],
        "license_model": "A tier (NG-SIEM, Enterprise or Premium) plus Analytics-tier ingestion in GB/day (minimum 100), plus endpoint and workload counts, plus add-ons.",
        "license_table": {
            "head": ["Tier", "Adds"],
            "rows": [
                ["NG-SIEM", "Analytics, data collection, automation, UEBA. For improving the SOC without replacing the SIEM and EDR on day one."],
                ["Enterprise", "One XDR agent per endpoint, Host Insights and Extended Threat Hunting data."],
                ["Premium", "Cloud Posture Security, Cloud Runtime Security (minimum 200 workloads), XTI, Threat Intel Management and ASM."],
            ],
        },
        "licensing": [
            "Only <strong>Analytics-tier</strong> ingestion counts toward the daily quota; Data Lake-tier data, XDR agent data and some PANW logs are counted separately or are free.",
            "Endpoint and workload pools can't borrow from each other. Over-count assets keep basic protection after a 14-day grace period. Extra posture workloads spill into spare runtime capacity, not the reverse.",
            "NG-SIEM agents don't include Host Insights or XTH, so buy those add-ons with the agents.",
            "Add-ons on every tier: ITDR, Forensics, Advanced Email Security, Exposure Management, DLP, Application Security, retention, compute units, and event forwarding.",
            "Agentic Endpoint Security isn't in any tier; buy it standalone and pair it with the XSIAM tenant.",
            "<strong>Expiration:</strong> 48 hours of access, 31 days of protection and retention, then decommission.",
            "Legacy <strong>Enterprise Plus</strong> licenses keep all Enterprise features, including cloud agents for runtime detection on Kubernetes nodes, OpenShift and cloud VMs.",
            "<strong>Keeping usage predictable:</strong> alert on ingestion (for example at 90% of the daily quota), send high-volume data to the Data Lake tier, and watch compute units for cold-storage queries. AI agents running XQL don't consume compute units.",
        ],
        "related": ["cortex-xdr", "cortex-agentix", "cortex-cloud", "cortex-exposure-management", "unit42-managed-services"],
        "sources": [
            ("Cortex XSIAM license tiers and product licenses", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
            ("XSIAM license allocation", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses/license-allocation"),
            ("Manage compute units", C + "cortex-xsiam/configure-cortex-xsiam/data-management/manage-compute-units"),
            ("Cortex XSIAM datasheet", None),
            ("License usage and guardrails", C + "cortex-xsiam/insights-and-tips-cortex-xsiam/data-and-platform-administration/license-usage-and-guardrails"),
        ],
    },
    {
        "slug": "cortex-agentix", "cat": "security-operations",
        "name": "Cortex AgentiX (and XSOAR)",
        "tagline": "Security automation and orchestration, evolved into a platform where AI agents and playbooks work cases alongside analysts.",
        "chips": ["SOAR", "Agentic AI", "Per user"],
        "summary": """<p>Cortex AgentiX is the platform for agentic AI in security operations, and the evolution of Cortex XSOAR (security orchestration,
automation and response). It provides case management, a marketplace of integrations and playbooks, threat intel management, and
AI agents that investigate, enrich and act, with humans in the loop where policy requires it. The same AgentiX engine powers the
Cortex Agentic Assistant inside XDR and XSIAM.</p>
<p>Cortex XSOAR is still documented (SaaS and on-premises 8.x, plus the 6.x FAQ) for existing deployments.</p>""",
        "capabilities": [
            "Case and incident management with collaboration (War Room).",
            "Unlimited integrations and automations; playbooks triggered by incidents or on schedules.",
            "AI agents with enterprise knowledge (SOPs, Confluence, SharePoint) working alongside analysts.",
            "Threat intel: feeds and indicators (TIM), and Extended Threat Intelligence (XTI) in Enterprise.",
        ],
        "analogy": """<p>Playbooks are <strong>recipes</strong> a kitchen follows step by step. AgentiX adds <strong>sous-chefs who can read the recipes,
improvise when an ingredient is missing, and ask the head chef before doing anything risky</strong>. Integrations are the
appliances they can operate.</p>""",
        "design": [
            "Count <strong>full users</strong> (read-write analysts and engineers); audit users are read-only.",
            "Estimate compute-unit consumption for heavy automation or querying, and buy extra CUs if needed.",
            "Use a development tenant (separate license) to build and test content before promoting it to production.",
            "Customers who mainly need case management plus playbooks fit Base; those who also need threat intel management fit Enterprise.",
        ],
        "license_model": "A yearly license per user, in Base (2 users included) and Enterprise (4 users included) editions; extra users and compute units can be added.",
        "license_table": {
            "head": ["", "AgentiX Base", "AgentiX Enterprise"],
            "rows": [
                ["Included users", "2 (add more)", "4 (add more)"],
                ["Compute units per year", "400", "800"],
                ["Incident history", "180 days", "180 days"],
                ["Integrations and automations", "Unlimited", "Unlimited"],
                ["Intel feeds", "5 active feeds, 100 indicators per fetch", "Unlimited, plus XTI"],
            ],
        },
        "licensing": [
            "Multi-year terms are available; the license is downloaded from Cortex Gateway.",
            "Incident retention can be extended with an add-on.",
            "Legacy XSOAR licenses: Threat Intel Management (2 users), Starter (2 users, case management for SOAR), and full XSOAR (4 users, SOAR plus TIM), plus MSSP and perpetual variants.",
        ],
        "related": ["cortex-xsiam", "cortex-xdr", "unit42-threat-intel"],
        "sources": [
            ("Understand Cortex AgentiX licenses", C + "cortex-agentix/learn-about-cortex-agentix/understand-cortex-agentix-licenses"),
            ("Understand Cortex XSOAR licenses", C + "cortex-xsoar-8-saas/learn-about-cortex-xsoar/understand-cortex-xsoar-licenses"),
            ("Cortex AgentiX and Agentic Assistant datasheets", None),
        ],
    },
    {
        "slug": "cortex-aes", "cat": "security-operations",
        "name": "Agentic Endpoint Security (AES)",
        "tagline": "Visibility, governance and runtime protection for the AI agents, MCP servers, extensions and packages on endpoints.",
        "chips": ["AI agents on endpoints", "Shadow AI", "Supply chain"],
        "summary": """<p>The endpoint attack surface now includes the <em>modern software stack</em>: AI coding agents (Claude Code, Cursor,
Windsurf), MCP servers, IDE and browser extensions, npm and PyPI packages, models, skills and plugins. These components often have
broad access to credentials, SSH keys and source code, update themselves, and aren't watched by traditional EDR, which focuses
on binaries. Cortex AES inventories all of it, rates its risk, enforces policy, and intercepts dangerous agent actions in real time.</p>""",
        "capabilities": [
            "<strong>AI-native visibility:</strong> a live inventory of apps, packages, extensions, MCP servers, models and skills, with what each can access and do.",
            "<strong>Context-aware risk:</strong> an LLM-driven risk engine, enriched by NVD, OSV and OpenSSF Scorecard.",
            "<strong>Governance:</strong> guardrails and policies, one-click remediation, and request-approval workflows integrated with Jira and ServiceNow.",
            "<strong>Real-time prevention:</strong> synchronous hooks in the agent's execution path block prompt injection, unauthorized tool calls and exfiltration.",
            "Native Application Control (allow, block or alert at program start) and an AI detection and response audit trail.",
        ],
        "analogy": """<p>EDR watches who comes through the building's doors. AI agents are <strong>contractors who were handed master keys and
can hire their own subcontractors</strong> (packages, MCP servers) without asking. AES is the <strong>site manager who keeps the
contractor roster, checks every subcontractor's references, and stops anyone who tries to carry the safe out</strong>.</p>""",
        "design": [
            "Runs on Windows, macOS and Linux. Turn it on with <em>AES run-mode: Enabled</em> in the Agent Settings profile.",
            "An existing XDR customer can upgrade to XDR ONE (simplest: one tenant, Standard agents) or buy standalone AES and <strong>pair</strong> it.",
            "Pair <em>before</em> setting up the standalone AES tenant. Pairing transfers no configuration or data, and agents installed from the AES tenant stop running AES.",
            "Pairing needs the same Customer Support Portal account, the same region, and Instance Administrator on both tenants. It can be done only once.",
            "XSIAM customers pair standalone AES with an XSIAM tenant that includes XDR.",
        ],
        "license_model": "Standalone PAN-CORTEX-AES (its own AES tenant, can be paid with Flex Credits), or included in Cortex XDR ONE.",
        "licensing": [
            "<strong>XDR ONE:</strong> XDR Pro plus AES in the XDR tenant. Upgrade from XDR Pro or from an AES tenant (settings and data carry over). Not available with Flex Credits.",
            "<strong>Standalone AES:</strong> a separate AES tenant that supports only the <em>Targeted</em> agent type. With Flex Credits, the tenant and region are set up in the Customer Support Portal.",
            "Runtime Protection and AI Detection &amp; Response needs the AES license; Native Application Control needs XDR ONE or AES.",
            "If an XDR or XSIAM tenant already exists, pair the AES tenant with it to manage AES from there.",
        ],
        "related": ["cortex-xdr", "cortex-xsiam", "prisma-airs", "ai-access-security"],
        "sources": [
            ("Cortex AES tenants", C + "cortex-xdr/onboard-cortex-xdr/cortex-aes-tenants"),
            ("Pair Cortex AES for existing Cortex XDR customers", C + "cortex-xdr/onboard-cortex-xdr/cortex-aes-tenants/pair-cortex-aes-for-existing-cortex-xdr-customers"),
            ("Activate Cortex AES tenant", C + "gateway-guide/activate-a-tenant/activate-cortex-aes-tenant"),
            ("Cortex XSIAM license tiers and product licenses (AES pairing)", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
            ("Cortex Agentic Endpoint Security solution brief", None),
        ],
    },
    {
        "slug": "cortex-xpanse", "cat": "security-operations",
        "name": "Cortex Xpanse",
        "tagline": "Attack surface management: continuously discovers what an organization exposes to the internet, and fixes it.",
        "chips": ["ASM", "Outside-in"],
        "summary": """<p>Cortex Xpanse scans the whole internet continuously and attributes what it finds to the customer: forgotten cloud
instances, exposed RDP, expired certificates, shadow IT, and acquired companies' assets. Organizations can't protect what they
don't know they own, and attackers scan for these exposures within minutes of a new vulnerability. <strong>Expander</strong> is
the core ASM product. Add-ons validate and remediate what it finds.</p>""",
        "capabilities": [
            "<strong>Expander:</strong> SaaS and APIs that discover and monitor on-premises and cloud assets across the internet.",
            "<strong>Active Response:</strong> playbooks that find the owner, open tickets, and remediate through cloud integrations, firewall block rules or endpoint isolation.",
            "<strong>Attack Surface Testing:</strong> with approval, runs benign exploits daily to confirm whether inferred CVEs are real.",
            "<strong>Link</strong> and <strong>Third Party Assess:</strong> continuous or point-in-time views of suppliers' and M&amp;A targets' exposure.",
        ],
        "analogy": """<p>Xpanse is <strong>a burglar's-eye survey of your property, taken every day from the street</strong>. It finds the side gate
nobody remembered building and the window someone left open, then (with Active Response) sends someone to close it.</p>""",
        "design": [
            "Size by the customer's network and internet footprint (registered IP space, domains, cloud accounts).",
            "Connect it to ticketing, SOAR and the firewall so findings lead to fixes.",
            "Inside XSIAM or XDR, ASM is available as a module (included in XSIAM Premium, an add-on elsewhere), with no separate Xpanse console.",
        ],
        "license_model": "Expander is a base platform SKU plus a SKU sized to the network; Active Response and Attack Surface Testing are add-ons. Within XSIAM or XDR, ASM is an add-on or (XSIAM Premium) included.",
        "licensing": [
            "Expander requires the base platform SKU plus a size-based SKU.",
            "Active Response and Attack Surface Testing are add-on modules for Expander.",
            "Link and Third Party Assess are separate SaaS products for third-party risk.",
        ],
        "related": ["cortex-exposure-management", "cortex-xsiam", "cortex-agentix"],
        "sources": [
            ("Cortex Xpanse licenses", C + "cortex-xpanse/readme/cortex-xpanse-licenses"),
            ("Cortex XSIAM license tiers and product licenses", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
        ],
    },
    {
        "slug": "cortex-exposure-management", "cat": "security-operations",
        "name": "Cortex Exposure Management",
        "tagline": "Consolidates vulnerabilities from every scanner, prioritizes what's actually exploitable, and automates the fix.",
        "chips": ["Vulnerability management", "Add-on"],
        "summary": """<p>Vulnerability scanners produce long lists; security and IT teams can fix only a fraction of them. Cortex Exposure
Management pulls in vulnerability and asset data from Cortex sensors (agent, ASM, Attack Surface Testing, cloud agentless,
container registry, serverless and network scanners) and third-party tools such as CrowdStrike and Qualys VMDR, deduplicates it,
and prioritizes it, taking into account compensating controls. It groups work by <em>fix</em>, so one patch closes the most risk, and
automates notifications, tickets and remediation.</p>""",
        "capabilities": [
            "A normalized, deduplicated view of exposures across sources.",
            "Precision filtering and detection of compensating controls; the Exposure Management Command Center.",
            "Fix-oriented case grouping and AI-assisted owner discovery.",
            "Automated remediation through available control surfaces.",
        ],
        "analogy": """<p>Scanners hand you a <strong>to-do list of 50,000 chores</strong>. Exposure Management is the <strong>planner who
crosses off the ones the alarm system already covers, groups the rest by which single trip to the hardware store fixes the most</strong>, and
books the handyman automatically.</p>""",
        "design": [
            "List the scanners and sensors already in place; the value comes from consolidating them.",
            "Agree priority criteria with IT (exploitability, exposure, asset criticality) before turning on automation.",
        ],
        "license_model": "An add-on to Cortex XDR, every XSIAM tier, and Cortex Cloud.",
        "licensing": [
            "Requires the Exposure Management add-on; it isn't included in any base tier.",
            "Available as a security add-on for XDR, XSIAM (NG-SIEM, Enterprise and Premium) and Cortex Cloud.",
        ],
        "related": ["cortex-xpanse", "cortex-xsiam", "cortex-cloud", "cortex-xdr"],
        "sources": [
            ("Learn about Exposure Management", C + "cortex-cloud-runtime-security/exposure-management/exposure-management/exposure-management"),
            ("Cortex XSIAM license tiers and product licenses", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
        ],
    },
]
