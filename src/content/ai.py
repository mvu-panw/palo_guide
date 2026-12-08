D = "https://docs.paloaltonetworks.com/"

PRODUCTS = [
    {
        "slug": "prisma-airs", "cat": "ai-security",
        "name": "Prisma AIRS",
        "tagline": "The AI security platform for apps, models and agents the business builds: runtime protection, supply chain, red teaming and inventory.",
        "chips": ["AI runtime security", "AI agents", "Software NGFW credits"],
        "summary": """<p>Prisma AIRS protects the AI systems an organization <em>builds and runs</em>: AI applications, the models
behind them, the data they reach (RAG stores, plugins, tools), and AI agents. AI apps are compound systems (models, vector databases,
plugins, web search), and each part is something an attacker can target with prompt injection, data leakage, malicious URLs in model
output, poisoned models or rogue tool calls.</p>
<p>The platform has several modules. <strong>AI Runtime Security</strong> inspects prompts and responses either on the network
(<em>network intercept</em>, a purpose-built NGFW for AI traffic) or from inside application code (<em>API intercept</em>).
<strong>AI Supply Chain Security</strong> (model security) scans models before you deploy them. <strong>AI Red Teaming</strong> attacks your AI
apps to find weaknesses. Discovery, inventory and posture modules, plus agent identity and AI gateway capabilities, round it out.</p>""",
        "capabilities": [
            "Detection of prompt injection, sensitive data leakage, malicious URLs, toxic content and agent threats in prompts and responses.",
            "Network intercept: application-layer inspection and segmentation of AI traffic across Google Cloud, AWS, Azure and calls to public model APIs, plus the full CDSS stack.",
            "API intercept: model-agnostic scanning from app code or low-code agent platforms, with no decryption; returns custom errors on detection.",
            "Discovery of AI apps, models, datasets and their connections (the \"neuron\" view), onboarded with Terraform templates.",
            "Model scanning (AI supply chain) and automated AI red teaming.",
        ],
        "analogy": """<p>If an AI app is a <strong>new employee who reads everything and talks to everyone</strong>, Prisma AIRS is the combination of
a <strong>background check</strong> before hiring (model scanning), a <strong>supervisor listening to every conversation</strong> who stops
them from leaking secrets or following a stranger's instructions (runtime security), and a <strong>mystery shopper</strong> who keeps
trying to trick them into misbehaving (red teaming).</p>""",
        "design": [
            "<strong>Network intercept vs. API intercept:</strong> network intercept protects AI traffic without code changes and adds network segmentation (VMs and containers, east-west). API intercept suits developers who want protection inside the app, any model, or SaaS and low-code agents. Many customers use both.",
            "Network intercept is sized like a software NGFW: vCPUs per instance times the number of instances in the deployment profile.",
            "API intercept is sized by monthly tokens, in billions; one token equals four characters of scanned text.",
            "Start with discovery to map which apps call which models and data, then place intercepts where the risk is.",
            "Securing <em>employee use</em> of public GenAI apps is a different problem; that's <a href=\"ai-access-security.html\">AI Access Security</a>. AI coding agents on laptops are covered by <a href=\"cortex-aes.html\">Agentic Endpoint Security</a>.",
        ],
        "license_model": "Bring-your-own license funded by Software NGFW credits: deployment profiles for network intercept (vCPUs × instances) and monthly token quotas for API intercept.",
        "licensing": [
            "All Prisma AIRS capabilities (AI Runtime Security, AI Supply Chain Security, AI Red Teaming) are funded from a <strong>Software NGFW credit pool</strong>. Create a deployment profile; all deployments from that profile share one auth code.",
            "<strong>API intercept:</strong> credits buy monthly tokens (in billions; 1 token = 4 characters), and the quota resets each calendar month.",
            "Per the activation guide, the network intercept instance license bundles CDSS (Advanced Threat Prevention, Advanced URL Filtering, Advanced WildFire, Advanced DNS Security, Enterprise DLP), Cloud Identity Engine and Strata Cloud Manager Pro. The API license includes SCM Pro, Enterprise DLP and Strata Logging Service.",
            "Existing CN-Series credits can be moved to a Prisma AIRS deployment profile; there's a documented migration path.",
            "<strong>API token profiles:</strong> set Monthly Tokens (Billions) in the deployment profile, as whole numbers in 1-billion steps (minimum 1 billion). Prompts, model responses and tool calls all count. Strata Cloud Manager rounds usage up, so it can show more than the support portal.",
            "<strong>HSF clusters</strong> need a free HSF subscription in the network intercept deployment profile. P-Nodes and S-Nodes share one auth code, and each instance draws credits for its CPU cores.",
            "<strong>SaaS Agent Security</strong> (with SSPM) can be enabled in the Prisma AIRS deployment profile.",
        ],
        "related": ["ai-access-security", "cortex-aes", "vm-series", "cn-series", "cortex-cloud"],
        "sources": [
            ("Prisma AIRS Licenses", D + "prisma-airs/ai-runtime-security/prisma-airs-licenses"),
            ("Prisma AIRS AI Runtime Security datasheet", None),
            ("Migrate Your CN-Series Firewall to Prisma AIRS Network Intercept", D + "cn-series/activation-and-onboarding/license-the-cn-series-firewall/migrate-cn-series-firewall-to-prisma-airs"),
            ("Token Based Licensing for AIRS Runtime API", D + "prisma-airs/activation-and-onboarding/token-based-licensing"),
            ("Licensing of an HSF Cluster", D + "prisma-airs/ai-runtime-security/airs-vm-firewall/licensing-of-a-hsf-cluster"),
            ("SaaS Agent Security Licenses", D + "saas-agent-security/activation-and-onboarding/saas-agent-security-licenses"),
        ],
    },
    {
        "slug": "ai-access-security", "cat": "ai-security",
        "name": "AI Access Security",
        "tagline": "Visibility and control over the GenAI apps employees use, with inline DLP so sensitive data doesn't end up in a prompt.",
        "chips": ["GenAI apps", "Shadow AI", "Inline DLP"],
        "summary": """<p>Employees adopt ChatGPT, Copilot, Gemini, coding assistants and hundreds of smaller AI apps faster than IT can
review them. AI Access Security runs on the NGFW and Prisma Access (and in Prisma Browser). It discovers which GenAI apps are in
use and by whom, rates their risk, lets policy allow, limit or block each one, and uses Enterprise DLP to stop sensitive data from
being pasted or uploaded into prompts.</p>""",
        "capabilities": [
            "A GenAI app catalog with risk attributes, plus usage dashboards.",
            "Policy to allow, tolerate or block GenAI apps per user or group.",
            "Inline Enterprise DLP for prompts and uploads.",
        ],
        "analogy": """<p>AI Access Security is a <strong>receptionist for every AI chatbot employees talk to</strong>. It knows which chatbots are
reputable, keeps a log of who visited which one, and politely takes away the customer list before an employee hands it to a stranger.</p>""",
        "design": [
            "Enforcement happens where traffic is inspected (NGFW, Prisma Access or Prisma Browser), so decryption is needed to see prompts.",
            "Features available depend on the PAN-OS or Prisma Access data plane version, and on which other licenses (such as DLP) are active.",
            "For AI apps the company <em>builds</em>, use <a href=\"prisma-airs.html\">Prisma AIRS</a>.",
        ],
        "license_model": "A standalone license (production, eval and lab versions), or included in CASB-PA, CASB-X, Prisma Pro and Prisma Browser (browser-only dashboard).",
        "licensing": [
            "<strong>Standalone:</strong> AI Access Security production, EVAL (convert it to production when the evaluation ends) and LAB (non-production) licenses.",
            "<strong>CASB-PA and CASB-X</strong> include AI Access Security by default. In FedRAMP environments it's supported only through FedRAMP CASB-PA or CASB-X.",
            "<strong>Prisma Core</strong> gives visibility only (dashboard and tagging); <strong>Prisma Pro</strong> includes it fully.",
            "<strong>Prisma Browser</strong> licenses include the dashboard for browser traffic only; network-wide control needs AI Access or CASB-X.",
        ],
        "related": ["enterprise-dlp", "saas-security", "prisma-access", "prisma-browser", "prisma-airs"],
        "sources": [
            ("AI Access Security Licenses", D + "ai-access-security/activation-and-onboarding/ai-access-security-licenses"),
            ("Enterprise DLP Licenses", D + "enterprise-dlp/activation-and-onboarding"),
        ],
    },
]
