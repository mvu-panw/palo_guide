C = "https://cortex-docs.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "cortex-cloud", "cat": "cloud-security",
        "name": "Cortex Cloud",
        "tagline": "The CNAPP on the Cortex platform: cloud posture, data and AI posture, workload runtime protection, and application security.",
        "chips": ["CNAPP", "CSPM / CWP / CDR", "Per workload"],
        "summary": """<p>Cortex Cloud is the cloud-native application protection platform (CNAPP), the successor to Prisma Cloud, rebuilt on the
Cortex data platform shared with XDR and XSIAM. It has two main licenses. <strong>Cloud Posture Management</strong> is agentless:
it scans cloud accounts for misconfigurations, excessive permissions, exposed data, AI risk and attack surface.
<strong>Cloud Runtime Security</strong> adds the agent and runtime protection: workload protection, web app and API
security, and cloud detection and response, so the customer can stop attacks as well as find risk.</p>""",
        "capabilities": [
            "Posture: CSPM, CIEM, ASPM, DSPM, AI-SPM, cloud attack surface management and Kubernetes posture.",
            "Runtime: Cloud Workload Protection (CWP), Web Application and API Security (WAAS), and cloud detection and response.",
            "Application security add-on: IaC scanning, software composition analysis (SCA) and secrets scanning.",
            "Same agent, data lake, analytics and automation as Cortex XDR and XSIAM, so cloud incidents land in the same SOC workflow.",
        ],
        "analogy": """<p>Posture management is a <strong>building inspector</strong> who walks every floor of your cloud looking for unlocked doors,
over-issued master keys and valuables left in the lobby. Runtime security is the <strong>security guard who's on duty all night</strong>
and tackles anyone who actually breaks in. Cortex Cloud gives you both, and they report to the same control room as your endpoints (XSIAM).</p>""",
        "design": [
            "Count workloads by type using the billable-unit table (below). Cloud estates are ephemeral, so look at averages, not peaks.",
            "Onboard cloud accounts with the CSP onboarding wizard. Comprehensive onboarding (CSPM, CIEM, agentless disk scanning, AI-SPM, DSPM) needs Posture, Runtime or XSIAM Premium.",
            "Put the agent on workloads that need runtime prevention; leave the rest agentless for posture only.",
            "For XSIAM customers, the Premium tier already includes Cloud Posture and Cloud Runtime Security.",
        ],
        "license_model": "An annual subscription sized by protected workloads, measured on a 90-day average, for Cloud Posture Management and/or Cloud Runtime Security, plus add-ons.",
        "license_table": {
            "head": ["Workload type", "Counts as 1 billable workload"],
            "rows": [
                ["VM (with or without containers)", "1 VM"],
                ["Endpoint", "1 endpoint"],
                ["Container as a service (CaaS)", "10 agent-protected managed containers"],
                ["Cloud storage buckets", "10 buckets"],
                ["Managed cloud databases (PaaS)", "2 databases"],
                ["Database-as-a-service storage", "1 TB stored"],
                ["SaaS users", "10 users"],
                ["On-premises data assets", "1 connection"],
                ["Cloud ASM (service)", "4 unmanaged assets"],
                ["Container images in registries", "10 image scans per deployed workload are free; beyond that, 10 scans"],
            ],
            "caption": "From the Cortex Cloud \"Understand license plans\" page.",
        },
        "licensing": [
            "<strong>Fair-usage metering:</strong> usage is a 90-day average, which smooths out spikes from ephemeral workloads. Buy capacity for the total you intend to protect.",
            "<strong>Cloud Runtime</strong> includes posture scanning and runtime protection on the same asset, with no double counting.",
            "<strong>Spillover only goes from Posture to Runtime:</strong> extra posture workloads use spare runtime capacity, never the reverse.",
            "<strong>Security add-ons:</strong> data ingestion, Application Security (IaC, SCA, secrets), Enterprise Runtime Security (XDR), ITDR, forensics, Host Insights, XTH, Advanced Email Security, DLP.",
            "<strong>Capacity add-ons:</strong> data retention per dataset, and compute units for queries.",
            "License status is under <em>Settings → Cortex License</em>.",
        ],
        "related": ["cortex-xsiam", "cortex-xdr", "cortex-exposure-management", "prisma-airs"],
        "sources": [
            ("Understand license plans (Cortex Cloud)", C + "cortex-cloud-posture-management/get-started/understand-license-plans"),
            ("Cortex XSIAM license tiers and product licenses", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
            ("Understand CSP onboarding tiers and licensing", C + "cortex-xsiam/configure-cortex-xsiam/cortex-xsiam-data-sources/cloud-service-provider-csp-onboarding/understand-csp-onboarding-tiers-and-licensing"),
        ],
    },
]
