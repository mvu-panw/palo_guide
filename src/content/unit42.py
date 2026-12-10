W = "https://www.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "unit42-incident-response", "cat": "unit-42",
        "name": "Unit 42 Incident Response and Retainer",
        "tagline": "Breach response from Unit 42's responders, with a prepaid retainer that also funds proactive assessments.",
        "chips": ["Incident response", "Retainer", "Proactive services"],
        "summary": """<p>When a customer is breached, Unit 42 responders investigate, contain, eradicate and help recover, and support the legal
and insurance process. Unit 42 is an approved IR provider for more than 50 major cyber insurance carriers and a preferred partner to
more than 150 law firms. Before an incident, the same team runs proactive services that assess, test and strengthen defenses.</p>
<p>The <strong>Unit 42 Retainer</strong> puts this on speed dial. The customer buys <strong>prepaid credits</strong> with an SLA, gets
a dedicated contact and prearranged channel, and can spend unused credits on proactive services instead of losing them.</p>""",
        "capabilities": [
            "Incident response: investigation, containment, eradication and recovery.",
            "Proactive services: posture assessments, testing and readiness work, paid from the same retainer credits.",
            "SLA-driven response (the best SLA targets 2 hours), with a dedicated Unit 42 contact.",
            "Unit 42 Arcade portal for 24/7 visibility into engagements and retainer usage.",
        ],
        "analogy": """<p>The retainer is <strong>a fire brigade on a subscription</strong>. You prepay, they already know your building's floor plan and
have a direct line, so they arrive fast. In a year with no fires, you spend the same credits on fire drills and inspections instead.</p>""",
        "design": [
            "Pick the SLA and credit level from the customer's SecOps maturity and budget; mature SOCs may need less hands-on help.",
            "Check the customer's cyber insurance carrier: Unit 42 is on the approved panel for many carriers, which simplifies claims.",
            "Plan to use leftover credits on proactive work, such as tabletop exercises and assessments, before the term ends.",
        ],
        "license_model": "Services, not software. The retainer is bought as prepaid credits with a chosen SLA; one-off engagements are scoped individually.",
        "licensing": [
            "<strong>Retainer:</strong> prepaid credits at a level that fits budget and response needs, with flexible SLAs and rates.",
            "Credits apply to incident response or to proactive assessment and testing services.",
            "Managed services (MDR, Managed XSIAM) include their own breach response guarantee; see <a href=\"unit42-managed-services.html\">Managed Services</a>.",
        ],
        "related": ["unit42-managed-services", "unit42-threat-intel", "cortex-xsiam"],
        "sources": [
            ("Unit 42 Retainer", W + "unit42/retainer"),
            ("Unit 42 Incident Response", W + "unit42/respond"),
            ("Unit 42: strengthen your defenses (proactive services)", W + "unit42/strengthen-your-defenses"),
        ],
    },
    {
        "slug": "unit42-managed-services", "cat": "unit-42",
        "name": "Unit 42 Managed Services (MDR and Managed XSIAM)",
        "tagline": "Unit 42 experts run detection, hunting and response 24/7 on the customer's Cortex platform.",
        "chips": ["MDR", "Managed XSIAM", "24/7"],
        "summary": """<p>Many teams can't staff a 24/7 SOC. Unit 42 Managed Detection and Response (MDR) has Unit 42 analysts monitor, triage,
hunt, investigate and respond for the customer, natively inside Cortex, so the customer sees the same console, incidents and
actions. Investigations span endpoint, network, cloud and identity telemetry. Unit 42 reports reducing MTTR by up to 90%.</p>
<p><strong>Managed XSIAM</strong> extends this to the whole XSIAM platform, adding the SOC engineering work (data onboarding,
detection engineering, automation) that gets full value from XSIAM.</p>""",
        "capabilities": [
            "24/7 monitoring, triage, proactive threat hunting, and managed response and remediation.",
            "Threat and impact reports with recommendations.",
            "Managed XSIAM Pro: full-cycle response across all data sources in XSIAM (including third-party EDR), proactive rule deployment, data health checks, and a <strong>breach response guarantee of 250 hours</strong> of IR.",
            "Managed XSIAM Premium: everything in Pro, plus a designated threat hunter and a designated SOC engineer (data and detection engineering, custom automation).",
            "Managed Threat Hunting (MTH): 24/7 hunting and reports only; the customer keeps response.",
            "Managed Agentic Endpoint Security: 24/7 monitoring, hunting and response for AI agents and tools on endpoints running Cortex AES.",
        ],
        "analogy": """<p>Buying XDR or XSIAM is buying a <strong>state-of-the-art security control room</strong>. Managed services <strong>staff the control
room around the clock</strong> with people who have seen thousands of break-ins. With Managed XSIAM Premium they also employ the
engineer who keeps rewiring the cameras as the building changes.</p>""",
        "design": [
            "MDR fits customers on Cortex XDR who lack 24/7 coverage; Managed XSIAM fits XSIAM customers who also lack SOC engineering capacity.",
            "Agree on response authority up front. In <em>Settings → Configuration → Managed Services</em> the customer sets Yes, Inform (ask first) or No for eight response actions (such as isolate endpoint, live terminal, run script, destroy file), separately for servers and workstations, plus ordered escalation contacts and a report email list.",
            "Unit 42 MDR runs natively in the Cortex console and isn't a service on top of another vendor's EDR. To keep CrowdStrike or another EDR, use Managed XSIAM with that telemetry ingested into XSIAM, or a Palo Alto Networks MSSP partner (XSIAM supports MSSP multi-tenant licensing).",
            "Use Premium where the customer has many custom data sources or needs custom detections and playbooks.",
        ],
        "license_model": "A managed-service subscription bought alongside the Cortex XDR or XSIAM license (MDR is an XDR add-on; Managed XSIAM has Pro and Premium tiers).",
        "licensing": [
            "MDR and Managed Threat Hunting are add-ons to <strong>Cortex XDR Pro</strong> per endpoint; they aren't available on XDR Prevent.",
            "MTH needs an MTH license plus a Cortex license covering at least <strong>500 endpoints</strong>.",
            "Managed XSIAM is sold in <strong>Pro</strong> and <strong>Premium</strong> tiers; Pro includes the 250-hour breach response guarantee.",
            "The underlying Cortex licenses are still required; the service adds the people.",
            "<strong>Cheat sheet:</strong> <a href=\"../assets/docs/unit42-mdr-cheatsheet.pdf\">Unit 42 managed services cheat sheet (PDF)</a> covering what each service includes, licensing, prerequisites and third-party EDR options.",
        ],
        "related": ["cortex-xdr", "cortex-xsiam", "unit42-incident-response"],
        "sources": [
            ("Unit 42 Managed XSIAM solution brief", None),
            ("Unit 42 Managed Detection and Response", W + "unit42/respond/managed-detection-response"),
            ("Cortex XDR datasheet (add-on list)", None),
            ("Unit 42 MDR Service datasheet", W + "resources/datasheets/unit42-managed-detection-and-response"),
            ("Unit 42 Managed Threat Hunting", W + "unit42/respond/managed-threat-hunting"),
            ("Unit 42 Managed Agentic Endpoint Security", W + "unit42/respond/managed-agentic-endpoint-security"),
            ("Managed threat hunting (Cortex XDR docs)", "https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/security-operations-and-response/managed-threat-hunting"),
            ("Configure actions permissions", "https://cortex-docs.paloaltonetworks.com/cortex-xdr/configure-cortex-xdr/managed-services-configuration/configure-actions-permissions"),
            ("MSSP multi-tenant (Cortex XSIAM)", "https://cortex-docs.paloaltonetworks.com/cortex-xsiam/configure-cortex-xsiam/multi-tenant/what-is-cortex-xsiam-multi-tenant/mssp-multi-tenant"),
            ("Palo Alto Networks MSSP partners", W + "partners/managed-security-service-providers"),
        ],
    },
    {
        "slug": "unit42-threat-intel", "cat": "unit-42",
        "name": "Unit 42 Threat Intel Services",
        "tagline": "Direct access to Unit 42 analysts for threat context and guidance tailored to the customer.",
        "chips": ["Threat intelligence", "Analyst access"],
        "summary": """<p>Most organizations don't need more threat data; they need to know which threats matter to them, why, and what to do.
Unit 42 Threat Intel Services is an ongoing intelligence partnership. Analysts draw on Unit 42 research, global telemetry and frontline
IR cases to deliver curated intelligence on actors, malware, vulnerabilities and campaigns, tailored to the customer's environment.
It's delivered through the Unit 42 Arcade portal and mobile app.</p>""",
        "capabilities": [
            "Threat profile assessment, a threat feed, and early emerging-threat research.",
            "Analyst on demand, requests for information (RFIs), and one-to-one threat briefings.",
            "Threat actor and malware profiles (battle cards); agentic malware analysis (xMRE).",
            "Ask 42 AI for AI-generated summaries.",
            "Premium extras: a designated cyber threat intelligence analyst, and deep and dark web monitoring for exposed credentials and data.",
        ],
        "analogy": """<p>A threat feed is <strong>a national weather service bulletin</strong>. Unit 42 Threat Intel is <strong>a meteorologist on call
for your farm</strong>, who tells you which storm is heading for your fields, when, and which crops to cover first.</p>""",
        "design": [
            "Define the intelligence requirements first (industry, regions, crown jewels, executive concerns) so the analysts can tailor output.",
            "Feed indicators into Cortex (AgentiX or XSIAM threat intel management) so intelligence turns into detections and blocks.",
        ],
        "license_model": "A services subscription; the designated analyst and dark-web monitoring are premium add-on services.",
        "licensing": [
            "Sold as an intelligence services engagement; scope and add-ons (designated CTI analyst, deep and dark web service) set the price.",
        ],
        "related": ["cortex-agentix", "cortex-xsiam", "unit42-incident-response"],
        "sources": [
            ("Unit 42 Threat Intel Services datasheet", None),
            ("Unit 42 threat research", "https://unit42.paloaltonetworks.com/"),
        ],
    },
]
