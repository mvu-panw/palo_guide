W = "https://www.paloaltonetworks.com/"

_LICENSE_NOTE = ("The public datasheets and docs used for this guide don't publish Idira license metrics. "
                 "Confirm SKUs and metrics with the identity specialist or the price list before quoting.")

PRODUCTS = [
    {
        "slug": "idira-pam", "cat": "identity-security",
        "name": "Idira Privileged Access Management",
        "tagline": "Vaulting, rotation, just-in-time access and session control for every privileged identity, human or machine.",
        "chips": ["PAM", "Zero standing privilege", "FedRAMP"],
        "summary": """<p>Attackers prefer logging in to hacking in, and privileged accounts are the keys they want most. Idira Privileged Access
Management, built on the Idira Identity Security Platform, discovers privileged accounts across hybrid and cloud environments,
vaults and rotates their credentials, and replaces standing admin rights with <strong>zero standing privileges (ZSP)</strong> and
<strong>just-in-time (JIT)</strong> access that's granted when needed and removed when the session ends. It also monitors privileged
sessions and stops identity-based attacks in progress.</p>""",
        "capabilities": [
            "Continuous discovery of identities and entitlements, with attack-path mapping and AI-driven onboarding recommendations.",
            "Credential vaulting and policy-based automatic rotation for passwords and secrets.",
            "Agentless, VPN-less session access to Windows, *nix, Kubernetes and databases, with ephemeral methods such as signed SSH certificates and temporary local users.",
            "ZSP for cloud consoles (AWS, Azure, Google Cloud) without breaking native tooling.",
            "Real-time detection and termination of compromised sessions, plus unified audit trails.",
        ],
        "analogy": """<p>Traditional admin access is <strong>handing out permanent master keys</strong>. Idira PAM is a <strong>hotel key desk</strong>:
you get a key card for exactly the room you need, it stops working when you check out, the desk records every door you opened,
and it can deactivate your card mid-stay if you start trying other doors.</p>""",
        "design": [
            "Start with discovery and a risk assessment to find unmanaged privileged accounts and attack paths, then onboard the riskiest first.",
            "Decide which targets get vaulted credentials and which can move straight to ephemeral, zero-standing access.",
            "Integrate privileged session signals with the SOC (Cortex XSIAM or ITDR) so identity attacks show up next to endpoint and network evidence.",
        ],
        "license_model": "A SaaS subscription on the Idira platform; metrics aren't in the public sources, so confirm them with the specialist.",
        "licensing": [_LICENSE_NOTE],
        "related": ["idira-epm", "idira-iga", "cortex-xsiam"],
        "sources": [
            ("Idira Privileged Access Management At a Glance", None),
            ("Idira: The Identity Security Platform", W + "idira"),
        ],
    },
    {
        "slug": "idira-epm", "cat": "identity-security",
        "name": "Idira Endpoint Privilege Manager",
        "tagline": "Removes local admin rights from workstations and servers, elevating specific approved processes instead of users.",
        "chips": ["EPM / PEDM", "Least privilege"],
        "summary": """<p>Unmanaged local admin rights are how attackers disable security tools, harvest credentials and move laterally. Idira
Endpoint Privilege Manager removes standing admin rights across Windows, macOS and Linux and replaces them with <strong>policy-based
elevation of specific, approved processes</strong>, not the user. It adds application control and ring-fencing, so even allowed apps
can't do things they shouldn't, which now includes AI agents running on the endpoint.</p>""",
        "capabilities": [
            "Removal of local admin rights, with just-in-time, policy-driven elevation of specific processes.",
            "Application control and ring-fencing of allowed applications.",
            "Credential theft protection and controls for agentic AI on the endpoint.",
            "Datasheet-reported outcomes: about 40% fewer helpdesk tickets for permissions and software requests; a 74% reduction in over-privileged accounts.",
        ],
        "analogy": """<p>Instead of giving every employee the <strong>building manager's master key</strong> in case they need to change a light bulb,
EPM keeps a <strong>maintenance kiosk</strong>: tell it which approved job you need done, and it does exactly that job for you, and nothing else.</p>""",
        "design": [
            "Roll out in phases: monitor first to learn which elevations users actually need, then build policies, then remove admin rights.",
            "Pair it with an EDR (Cortex XDR) because the two cover different halves of the attack: privilege versus malicious behavior.",
        ],
        "license_model": "A SaaS subscription on the Idira platform; metrics aren't in the public sources, so confirm them with the specialist.",
        "licensing": [_LICENSE_NOTE],
        "related": ["idira-pam", "cortex-xdr", "cortex-aes"],
        "sources": [
            ("Idira Endpoint Privilege Manager datasheet", None),
            ("Idira: The Identity Security Platform", W + "idira"),
        ],
    },
    {
        "slug": "idira-iga", "cat": "identity-security",
        "name": "Idira Identity Governance and Administration",
        "tagline": "Automates the identity lifecycle and access reviews, with privileged access governed in the same process.",
        "chips": ["IGA", "Access reviews", "Lifecycle"],
        "summary": """<p>Identity Governance and Administration answers "who has access to what, why, and should they still?" Idira IGA discovers
every identity, application and entitlement into one system of record. It automates joiner, mover and leaver provisioning with
AI-based recommendations, and turns periodic access reviews into an automated control. Unlike stand-alone IGA tools, it governs
<em>privileged</em> access (from Idira PAM) in the same reviews and policies.</p>""",
        "capabilities": [
            "A unified inventory of identities, applications and entitlements, flagging toxic combinations and orphan accounts.",
            "Automated user access reviews with AI pre-approvals and auditor-ready evidence.",
            "AI-assisted lifecycle automation from onboarding to deprovisioning.",
            "Governance of standing and just-in-time privileged access alongside standard access.",
        ],
        "analogy": """<p>IGA is the company's <strong>HR file for access</strong>. Every badge, key and system login is recorded against a person,
reviewed on schedule by their manager, updated when they change teams, and taken back on their last day.</p>""",
        "design": [
            "Connect authoritative sources (HR system, directories) first. Governance is only as good as the identity data.",
            "Prioritize the applications that compliance audits care about, then expand.",
        ],
        "license_model": "A SaaS subscription on the Idira platform; metrics aren't in the public sources, so confirm them with the specialist.",
        "licensing": [_LICENSE_NOTE],
        "related": ["idira-pam", "idira-epm"],
        "sources": [
            ("Idira Identity Governance and Administration At a Glance", None),
            ("Idira: The Identity Security Platform", W + "idira"),
        ],
    },
]
