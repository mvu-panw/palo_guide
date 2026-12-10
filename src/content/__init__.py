"""Site content. Each product is a dict; build.py renders them.

Product keys:
  slug, name, cat, tagline, chips (optional list), summary (HTML), capabilities (list),
  analogy (HTML), design (list of HTML bullets), sizing_table (optional {head, rows, caption}),
  license_model (one line, also used on the licensing overview), licensing (list),
  license_table (optional), related (list of slugs), sources (list of (title, url-or-None)).
  A source with url None is a public datasheet cited by title.
"""
from . import network, sase, ai, cloud, secops, identity, unit42

CHECKED = "December 10, 2026"

CATEGORIES = [
    {"slug": "network-security", "name": "Network Security",
     "blurb": "Strata: next-generation firewalls in every form factor, the cloud-delivered security services that run on them, and the tools that manage them.",
     "intro": "The Strata portfolio. One operating system, PAN-OS, runs on hardware, virtual, container and cloud-managed firewalls. "
              "Cloud-delivered security services add threat, malware, URL, DNS, device and data protection on top, "
              "and Panorama or Strata Cloud Manager manages the lot."},
    {"slug": "sase", "name": "SASE",
     "blurb": "Prisma SASE: cloud-delivered security for users and branches, SD-WAN, the secure browser, remote access and digital experience monitoring.",
     "intro": "Prisma SASE moves the firewall's security stack into the cloud for remote users and branch offices, "
              "connects sites with SD-WAN, and adds a secure enterprise browser and experience monitoring."},
    {"slug": "ai-security", "name": "AI Security",
     "blurb": "Securing how employees use AI apps, and securing the AI apps, models and agents the business builds.",
     "intro": "Two sides of AI security: <strong>AI Access Security</strong> governs the GenAI apps employees use, and "
              "<strong>Prisma AIRS</strong> protects the AI applications, models and agents an organization builds and runs. "
              "Agentic Endpoint Security, for AI agents on laptops, lives under Security Operations."},
    {"slug": "cloud-security", "name": "Cloud Security",
     "blurb": "Cortex Cloud: posture, runtime protection and application security for cloud workloads.",
     "intro": "Cortex Cloud is the cloud-native application protection platform (CNAPP). It finds risk in cloud configuration, "
              "identities, data and code, and stops attacks on running workloads, on the same Cortex data platform as XDR and XSIAM."},
    {"slug": "security-operations", "name": "Security Operations",
     "blurb": "Cortex: endpoint protection, the AI-driven SOC platform, automation, attack surface and exposure management.",
     "intro": "The Cortex portfolio for the security operations center: one agent and one data lake underneath XDR, XSIAM, "
              "AgentiX automation, attack surface management, exposure management and Agentic Endpoint Security."},
    {"slug": "identity-security", "name": "Identity Security",
     "blurb": "Idira: privileged access, endpoint privilege and identity governance.",
     "intro": "Idira is the identity security platform: privileged access management, endpoint privilege management, and identity "
              "governance and administration, covering human, machine and AI-agent identities."},
    {"slug": "unit-42", "name": "Unit 42",
     "blurb": "The threat intelligence and services team: incident response, managed detection and response, and threat intel.",
     "intro": "Unit 42 is Palo Alto Networks' threat research and security consulting team. Customers buy its people and "
              "expertise as services, alongside or on top of the products."},
]

PRODUCTS = (network.PRODUCTS + sase.PRODUCTS + ai.PRODUCTS + cloud.PRODUCTS + secops.PRODUCTS
            + identity.PRODUCTS + unit42.PRODUCTS)
