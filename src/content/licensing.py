D = "https://docs.paloaltonetworks.com/"
C = "https://cortex-docs.paloaltonetworks.com/"

LICENSING_PAGE = {
    "lede": "There isn't one licensing model; there are about eight, and most products use one or two of them. "
            "Learn the patterns below and any product's licensing becomes a variation on one you already know.",
    "body": """
<section id="patterns">
<h2>The eight licensing patterns</h2>
<div class="table-wrap"><table><thead><tr><th>Pattern</th><th>What you count</th><th>Where it's used</th></tr></thead><tbody>
<tr><td><strong>1. Appliance + support + subscriptions</strong></td><td>Boxes, then one subscription per box per service</td><td>Hardware NGFWs, Panorama M-Series, WildFire appliance</td></tr>
<tr><td><strong>2. Software NGFW credits</strong></td><td>A prepaid credit pool spent on vCPUs, services or tokens through <em>deployment profiles</em></td><td>VM-Series, CN-Series, Cloud NGFW, Prisma AIRS, SCM for VM-Series, Device Security on VM-Series</td></tr>
<tr><td><strong>3. Cloud marketplace PAYG</strong></td><td>Resource-hours and GB processed, billed by AWS or Azure</td><td>Cloud NGFW, VM-Series marketplace images</td></tr>
<tr><td><strong>4. Users and bandwidth units</strong></td><td>Mobile users, Mbps, ION devices or sites</td><td>Prisma Access, Prisma SD-WAN, Advanced DNS Security Resolver (per user per year)</td></tr>
<tr><td><strong>5. Endpoints and workloads</strong></td><td>Agents (1:1), cloud workloads using billable-unit tables, often on a rolling average</td><td>Cortex XDR, XSIAM Enterprise/Premium, Cortex Cloud, Device Security X (per device)</td></tr>
<tr><td><strong>6. Data volume and compute</strong></td><td>GB/day ingested, retention periods, compute units for queries</td><td>Cortex XSIAM, XDR capacity add-ons, Strata Logging Service (legacy sized storage)</td></tr>
<tr><td><strong>7. Named users of a platform</strong></td><td>Analysts or protected users</td><td>Cortex AgentiX/XSOAR (full users), SaaS Security Data Security (users)</td></tr>
<tr><td><strong>8. Services</strong></td><td>Prepaid credits, SLAs, service tiers</td><td>Unit 42 Retainer, MDR, Managed XSIAM, Threat Intel Services</td></tr>
</tbody></table></div>
</section>

<section id="bundles">
<h2>Bundles worth knowing</h2>
<ul>
<li><strong>Precision AI Pro Bundle</strong> (NGFW): Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security, Advanced SD-WAN and Device Security in one SKU.</li>
<li><strong>CASB-X</strong> (Prisma Access + hardware NGFW): AI Access Security, Enterprise DLP and SaaS Security. <strong>CASB-PA</strong>: the Prisma Access-only version.</li>
<li><strong>Prisma Core / Pro / Platinum</strong> (Prisma Access tiers). Pro adds, for example, AI Access Security, Enterprise DLP, SaaS Security Inline, SSPM, ADEM and Strata Cloud Manager Pro.</li>
<li><strong>Strata Cloud Manager Pro</strong>: AIOps features, ADEM and Strata Logging Service (unlimited storage, 1-year retention) in one license.</li>
<li><strong>Cortex XDR ONE</strong>: XDR Pro plus Agentic Endpoint Security.</li>
<li><strong>Cortex XSIAM Premium</strong>: Enterprise plus Cloud Posture and Runtime Security, XTI, Threat Intel Management and ASM.</li>
</ul>
</section>

<section id="free">
<h2>Things that are free (or included)</h2>
<ul>
<li>Strata Cloud Manager <strong>Essentials</strong>, with NGFW, VM-Series on credits, Prisma Access and Prisma Agent or ELA SKUs.</li>
<li>GlobalProtect <strong>basic remote-access VPN</strong> on the NGFW (advanced features need the gateway license, now sold as the Prisma Agent license).</li>
<li><strong>Cloud Identity Engine</strong> (directory sync) for Prisma Access.</li>
<li>The <strong>HSF subscription</strong> for Prisma AIRS clusters (the instances still draw credits).</li>
<li>Advanced URL Filtering in <strong>every Prisma Access license</strong> and in Cloud NGFW for AWS.</li>
<li>Managing Cloud NGFW from Panorama doesn't use Panorama device licenses.</li>
</ul>
</section>

<section id="mechanics">
<h2>Common mechanics</h2>
<ul>
<li><strong>Where licenses live:</strong> Strata products are activated in the Customer Support Portal (auth codes, deployment profiles, credit pools) and the Common Services hub (tenants or tenant service groups, regions). Cortex products are activated in <strong>Cortex Gateway</strong>, and status is shown under <em>Settings → Cortex License</em>.</li>
<li><strong>Enterprise License Agreements (ELA)</strong> assign subscriptions in bulk, for example AIOps/SCM, Device Security and Enterprise DLP.</li>
<li><strong>Flex Credits</strong> can buy some Cortex products, such as standalone Agentic Endpoint Security, but not Cortex XDR ONE.</li>
<li><strong>End-of-sale moves to "Advanced" tiers:</strong> standard Threat Prevention and DNS Security are end-of-sale; the Advanced versions replace them. On Cloud NGFW for AWS, standard DNS and WildFire stop selling for new deployments on September 1, 2026.</li>
</ul>
</section>

<section id="grace">
<h2>Grace periods and expiry</h2>
<div class="table-wrap"><table><thead><tr><th>Product</th><th>Rule</th></tr></thead><tbody>
<tr><td>NGFW subscriptions</td><td>Daily system-log warnings from 30 days out; a license ends at 00:00 GMT the day after its end date. Panorama without support keeps managing and logging but gets no updates</td></tr>
<tr><td>CN-Series</td><td>Over-allocation: 30 days (Kubernetes Service mode) or 4 hours (DaemonSet) to add vCPUs</td></tr>
<tr><td>Cortex XDR / XSIAM</td><td>14-day grace before over-count enforcement. On expiry: 48 hours of tenant access, then 31 days of protection and retention, then decommission</td></tr>
<tr><td>Cortex Cloud</td><td>Usage measured on a 90-day average (fair usage)</td></tr>
<tr><td>Device Security</td><td>The term starts at activation or 90 days after purchase, whichever comes first. Trials run 60 days, extendable in 30-day steps</td></tr>
<tr><td>Prisma Agent (NGFW)</td><td>Evaluation for up to 90 days, extendable</td></tr>
<tr><td>Prisma Access</td><td>After expiry: 15 days of service with no config changes, instances shut down at day 15, tenant deleted at day 30</td></tr>
<tr><td>Cloud NGFW</td><td>When credits expire, the tenant reverts to marketplace PAYG; overage is always billed at PAYG</td></tr>
</tbody></table></div>
</section>
""",
    "sources": [
        ("What Happens When Licenses Expire?", D + "ngfw/getting-started/ngfw-compatible-subscriptions/what-happens-when-licenses-expire"),
        ("Your Prisma Agent License for NGFW Deployments", D + "prisma-agent/administration/license-and-activation/ngfw-support-for-prisma-agent/your-prisma-agent-license-for-ngfw-deployments"),
        ("Licensing of an HSF Cluster", D + "prisma-airs/ai-runtime-security/airs-vm-firewall/licensing-of-a-hsf-cluster"),
        ("Licenses and Activation for Device Security", D + "iot/activation-and-onboarding/licenses-and-activation-for-iot-security"),
        ("Cloud NGFW for AWS Pricing (EOS notice)", D + "cloud-ngfw-aws/reference/pricing"),
        ("Software NGFW Credits Activation", D + "common-services/subscription-and-tenant-management/software-ngfw-credits-activation"),
        ("Enterprise License Agreement Add-on Activation", D + "common-services/subscription-and-tenant-management/enterprise-license-agreement-add-on-activation"),
        ("Strata Cloud Manager Licenses", D + "strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support"),
        ("Your Prisma Access License", D + "prisma-access/activation-and-onboarding/your-prisma-access-license"),
        ("License the CN-Series Firewall", D + "cn-series/activation-and-onboarding/license-the-cn-series-firewall"),
        ("Cortex XDR license plan", C + "cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan"),
        ("Cortex XSIAM license tiers and product licenses", C + "cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses"),
        ("Understand license plans (Cortex Cloud)", C + "cortex-cloud-posture-management/get-started/understand-license-plans"),
        ("Precision AI Pro Bundle datasheet", None),
    ],
}
