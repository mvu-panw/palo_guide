"""Unit 42 managed services cheat sheet.

Builds two HTML files, then prints them to PDF with headless Chrome:

  python3 src/cheatsheets/unit42_mdr.py                 -> assets/docs/unit42-mdr-cheatsheet.pdf (public, committed)
  python3 src/cheatsheets/unit42_mdr.py --internal BLOCKS.py
      -> Unit42_MDR_Cheatsheet_INTERNAL.pdf next to BLOCKS.py (never commit)

The public build uses only public sources (listed at the end of the PDF). The internal build adds blocks loaded from a
Python file kept OUTSIDE this repo (a dict named BLOCKS with keys portfolio, includes, licensing, prereqs, third_party,
sources). Never copy those blocks, the internal PDF or its HTML into this repo.
"""
import argparse
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
D = "https://cortex-docs.paloaltonetworks.com/"
W = "https://www.paloaltonetworks.com/"

CSS = """
@page { size: Letter; margin: 0.45in 0.5in 0.5in; }
* { box-sizing: border-box; }
body { font: 9.2pt/1.38 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1d2430; margin: 0; }
h1 { font-size: 18pt; margin: 0 0 2px; color: #0b2e4f; }
.sub { color: #556; margin: 0 0 8px; font-size: 9pt; }
h2 { font-size: 11.5pt; color: #fff; background: #0b4f8a; padding: 3px 8px; margin: 12px 0 6px; border-radius: 3px;
     break-after: avoid; }
h3 { font-size: 10pt; margin: 8px 0 3px; color: #0b4f8a; break-after: avoid; }
p { margin: 3px 0 5px; }
ul { margin: 2px 0 6px; padding-left: 16px; }
li { margin: 1px 0; }
table { width: 100%; border-collapse: collapse; margin: 4px 0 8px; font-size: 8.6pt; break-inside: auto; }
tr { break-inside: avoid; }
th, td { border: 1px solid #c9d3de; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #e8eff6; }
td.c, th.c { text-align: center; }
.callout { border-left: 4px solid #e07a00; background: #fff6ea; padding: 5px 8px; margin: 6px 0; break-inside: avoid; }
.answer { border-left: 4px solid #1a7f37; background: #eef8f0; padding: 5px 8px; margin: 6px 0; break-inside: avoid; }
.internal { border: 1.5px dashed #b3261e; background: #fdf1f0; padding: 5px 8px; margin: 6px 0; }
.internal::before { content: "INTERNAL ONLY"; display: block; font-weight: 700; color: #b3261e; font-size: 7.5pt;
                    letter-spacing: .06em; }
.banner { background: #b3261e; color: #fff; font-weight: 700; text-align: center; padding: 4px; margin-bottom: 8px;
          font-size: 9pt; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.src { font-size: 7.8pt; color: #333; padding-left: 20px; }
.src a { color: #0b4f8a; }
.src .u { color: #555; word-break: break-all; }
.src li { margin: 0; }
.cite { font-size: 6.5pt; color: #0b4f8a; margin-left: 1px; }
.foot { font-size: 7.5pt; color: #667; margin-top: 8px; }
.pb { break-before: page; }
"""

Y, N = "✓", "—"


def table(head, rows, center_from=1):
    h = "".join(f'<th{" class=c" if i >= center_from else ""}>{c}</th>' for i, c in enumerate(head))
    body = ""
    for r in rows:
        body += "<tr>" + "".join(
            f'<td{" class=c" if i >= center_from and c in (Y, N) else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>"
    return f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>"


def internal(html, on):
    return f'<div class="internal">{html}</div>' if on and html else ""


SOURCES = [
    ("Unit 42 Managed Detection and Response (service page and FAQ)", W + "unit42/respond/managed-detection-response"),
    ("Unit 42 MDR Service datasheet", W + "resources/datasheets/unit42-managed-detection-and-response"),
    ("Unit 42 Managed Threat Hunting", W + "unit42/respond/managed-threat-hunting"),
    ("Unit 42 Managed XSIAM solution brief", W + "resources/datasheets/unit42-managed-xsiam"),
    ("Unit 42 Managed Agentic Endpoint Security", W + "unit42/respond/managed-agentic-endpoint-security"),
    ("Cortex XDR datasheet (XDR Prevent vs. XDR Pro add-on table)", W + "content/dam/pan/en_US/assets/pdf/datasheets/cortex-xdr.pdf"),
    ("Managed threat hunting (Cortex XDR docs)", D + "cortex-xdr/insights-and-tips-cortex-xdr/security-operations-and-response/managed-threat-hunting"),
    ("About managed threat hunting (Cortex XSIAM docs)", D + "cortex-xsiam/configure-cortex-xsiam/multi-tenant/about-managed-threat-hunting"),
    ("Managed Services in Cortex XDR", D + "cortex-xdr/detect-investigate-and-respond-to-threats/managed-services-in-cortex-xdr"),
    ("Managed Services in Cortex XSIAM", D + "cortex-xsiam/detect-investigate-and-respond-to-threats/managed-services-in-cortex-xsiam"),
    ("Managed Services configuration", D + "cortex-xdr/configure-cortex-xdr/managed-services-configuration"),
    ("Configure actions permissions", D + "cortex-xdr/configure-cortex-xdr/managed-services-configuration/configure-actions-permissions"),
    ("Manage escalation contacts", D + "cortex-xdr/configure-cortex-xdr/managed-services-configuration/manage-escalation-contacts"),
    ("Cortex XDR license plan", D + "cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan"),
    ("CrowdStrike data sources in Cortex XSIAM", D + "cortex-xsiam/configure-cortex-xsiam/cortex-xsiam-data-sources/vendor-specific-data-sources-and-connectors/crowdstrike"),
    ("MSSP multi-tenant (Cortex XSIAM)", D + "cortex-xsiam/configure-cortex-xsiam/multi-tenant/what-is-cortex-xsiam-multi-tenant/mssp-multi-tenant"),
    ("Palo Alto Networks MSSP partners", W + "partners/managed-security-service-providers"),
]



def build(i, extra=None):
    """Return the cheat sheet HTML. i=True adds the internal blocks from `extra` (loaded from outside the repo)."""
    extra = extra or {}
    parts = []
    if i:
        parts.append('<div class="banner">PALO ALTO NETWORKS INTERNAL – CONFIDENTIAL. Do not share with customers or '
                     'partners, and do not publish.</div>')
    parts.append(f"""
<h1>Unit 42 Managed Services cheat sheet: MDR, MTH and Managed XSIAM</h1>
<p class="sub">What each service includes, how it's licensed, what a customer needs before starting, and how it relates
to third-party SOC tools. {"Public and internal sources" if i else "Built from public Palo Alto Networks sources"};
checked December 2026. Numbers in brackets point to the sources on the last page. Service details change, so confirm specifics with your Palo Alto Networks account team or the current service description.</p>

<h2>1. The portfolio at a glance</h2>
""")
    parts.append(table(
        ["Service", "Runs on", "What you get", "Typical fit"],
        [
            ["<strong>Managed Threat Hunting (MTH)</strong>", "Cortex XDR or XSIAM (add-on)",
             "24/7 proactive hunting by Unit 42 across endpoint, network, cloud and identity data (third-party telemetry "
             "included). Threat reports, impact reports on emerging threats, direct access to hunters. Hunting and "
             "reporting; managed response comes with MDR.<sup class=cite>[3]</sup><sup class=cite>[7]</sup>",
             "Teams that run their own SOC but want expert hunting on top"],
            ["<strong>Managed Detection and Response (MDR)</strong>", "Cortex XDR Pro (add-on); also offered on XSIAM",
             "Everything in MTH, plus 24/7 monitoring, triage, investigation, containment and remediation, threat and "
             "posture reporting.<sup class=cite>[1]</sup><sup class=cite>[2]</sup>",
             "XDR customers without 24/7 SOC coverage"],
            ["<strong>Managed XSIAM Pro</strong>", "Cortex XSIAM",
             "MDR plus full-cycle response across <em>all</em> data sources in XSIAM (including third-party EDR), "
             "monitoring of customer-created correlation rules, rule deployment for emerging threats, data health "
             "checks and tuning, 250-hour Breach Response Guarantee.<sup class=cite>[4]</sup>",
             "XSIAM customers with many third-party sources or custom rules"],
            ["<strong>Managed XSIAM Premium</strong>", "Cortex XSIAM",
             "Pro plus a designated threat hunter and a designated SOC engineer: data-source mapping, custom correlation "
             "rules, custom playbooks.<sup class=cite>[4]</sup>",
             "XSIAM customers who need SOC engineering, not just monitoring"],
            ["<strong>Managed Agentic Endpoint Security</strong>", "Cortex Agentic Endpoint Security (AES)",
             "24/7 monitoring, investigation and response for AI agents and tools on endpoints, AI-focused hunting, "
             "AI posture and threat impact reports, policy guidance.<sup class=cite>[5]</sup>",
             "Customers rolling out AI agents and coding assistants on endpoints"],
        ], center_from=9))
    parts.append(internal(extra.get("portfolio", ""), i))

    parts.append("""
<h2>2. What each MDR service includes</h2>
<div class="cols"><div>
<h3>Unit 42 MDR on Cortex XDR<sup class=cite>[1]</sup><sup class=cite>[2]</sup></h3>
<ul>
<li><strong>24/7 monitoring</strong> of the customer's Cortex XDR environment, driven by service-level objectives (SLOs).</li>
<li><strong>Alert management and triage:</strong> automated and analyst review of alerts and incidents, plus BIOC/IOC rules
written for context.</li>
<li><strong>Escalation</strong> of incidents that need the customer's attention, using alert stitching mapped to MITRE ATT&amp;CK.</li>
<li><strong>Proactive threat hunting</strong> (MTH is included) on suspicious signals, Cortex analytics, custom rules and Unit 42
research, plus hunts when new vulnerabilities appear in the wild.</li>
<li><strong>Managed investigation and response:</strong> isolate endpoints, kill processes, remove malicious files and registry
keys, restore damaged files, and find root cause and scope from endpoint, network and cloud data.</li>
<li><strong>Posture work:</strong> gaps in hardening (security profiles, device control, host firewall, disk encryption),
vulnerabilities (CVEs) in installed applications, and host inventory review.</li>
<li><strong>Reporting:</strong> threat and impact reports, cyber hygiene reports and monthly summaries. Reports arrive by email and in
the console's <em>Managed Services</em> page.</li>
<li><strong>Co-managed console:</strong> the customer keeps full access and sees analyst activity in the same Cortex UI.</li>
</ul>
<h3>Coverage options</h3>
<p>Coverage starts with endpoints (workstations and servers) and can add <strong>network</strong> (firewall data for network traffic
analysis and network intrusion detection), <strong>cloud</strong> (host, traffic and audit logs) and <strong>identity</strong> (for
example AD and Workday analytics).<sup class=cite>[2]</sup></p>
</div><div>
<h3>How the customer controls response</h3>
<p>Under <em>Settings → Configuration → Managed Services</em>, the customer sets a permission for each response action,
separately for <strong>Servers</strong> and <strong>Workstations</strong>:<sup class=cite>[11]</sup><sup class=cite>[12]</sup></p>
""")
    parts.append(table(["Permission", "Meaning"], [
        ["<strong>Yes</strong>", "Unit 42 acts without asking first"],
        ["<strong>Inform</strong>", "Unit 42 asks the escalation contacts and waits for approval"],
        ["<strong>No</strong>", "Unit 42 never takes this action"],
    ], center_from=9))
    parts.append("""
<p>The eight governed actions are: retrieve endpoint files, initiate live terminal, isolate endpoint, run endpoint script,
destroy file, retrieve technical support files, terminate process and quarantine files.</p>
<p>The same page also holds an ordered <strong>escalation contact</strong> list (contacts are tried in order) and the <strong>report
email</strong> distribution list.<sup class=cite>[11]</sup><sup class=cite>[13]</sup></p>
""")
    parts.append(internal(extra.get("includes", ""), i))
    parts.append("</div></div>")

    parts.append('<h3>MDR vs. Managed XSIAM Pro vs. Premium<sup class=cite>[2]</sup><sup class=cite>[4]</sup></h3>')
    parts.append(table(["Capability", "MDR", "MSIAM Pro", "MSIAM Premium"], [
        ["Threat and zero-day hunting, high-fidelity threat intel, threat impact reports", Y, Y, Y],
        ["Designated threat hunter", N, N, Y],
        ["Incident monitoring and triage, alert management", Y, Y, Y],
        ["Investigation of endpoint and third-party incidents correlated with analytics; response to endpoint incidents", Y, Y, Y],
        ["Full extended response on third-party data sources", N, Y, Y],
        ["Monitoring of customer-created correlation rules", N, Y, Y],
        ["Host inventory and cyber hygiene assessments", Y, Y, Y],
        ["Data health checks and detector tuning; rules and automation for emerging indicators", N, Y, Y],
        ["SOC engineering: map new data sources, custom correlation rules, custom playbooks, designated SOC engineer", N, N, Y],
        ["Breach Response Guarantee (250 hours of incident response)", N, Y, Y],
    ]))

    parts.append("""
<h2>3. Licensing and prerequisites</h2>
<div class="cols"><div>
<h3>How it's licensed</h3>
<ul>
<li>Managed services are <strong>subscriptions on top of the Cortex license</strong>. The Cortex licenses are still required;
the service adds the people.<sup class=cite>[6]</sup></li>
<li><strong>MDR and MTH are add-ons to Cortex XDR Pro</strong> (per endpoint). They aren't available on XDR Prevent.<sup class=cite>[6]</sup></li>
<li><strong>MTH</strong> needs an MTH license <em>and</em> a Cortex license covering at least <strong>500 endpoints</strong> (XDR or XSIAM).<sup class=cite>[7]</sup><sup class=cite>[8]</sup></li>
<li><strong>Managed XSIAM</strong> is sold in <strong>Pro</strong> and <strong>Premium</strong> tiers on top of an XSIAM license.<sup class=cite>[4]</sup></li>
<li><strong>Managed AES</strong> runs on Cortex Agentic Endpoint Security, which comes with XDR ONE or a standalone AES license.<sup class=cite>[5]</sup><sup class=cite>[14]</sup></li>
<li>The <em>Managed Services</em> console pages appear only when the tenant subscribes to MTH, MDR or Managed XSIAM.<sup class=cite>[9]</sup><sup class=cite>[10]</sup></li>
</ul>
""")
    parts.append(internal(extra.get("licensing", ""), i))
    parts.append("""</div><div>
<h3>What the customer needs before MDR can start<sup class=cite>[9]</sup><sup class=cite>[11]</sup><sup class=cite>[12]</sup><sup class=cite>[13]</sup></h3>
<ol style="padding-left:16px;margin:2px 0 6px">
<li>An active <strong>Cortex XDR Pro</strong> (or XSIAM) tenant with the MDR subscription.</li>
<li><strong>Cortex agents deployed</strong> on the endpoints in scope, plus the network, cloud and identity sources the
customer wants covered, connected to the tenant.</li>
<li><strong>Managed Services configured</strong> in the tenant: an action-permission level for servers and workstations,
at least one escalation contact (required when any action is set to <em>Inform</em>), and a report distribution list.</li>
<li><strong>Roles</strong> that include the Managed Services action permission, so the customer's staff can assign, comment on
and close reports.</li>
<li>An agreed <strong>response authority</strong> and list of critical assets, agreed with Unit 42 during onboarding.</li>
</ol>
""")
    parts.append(internal(extra.get("prereqs", ""), i))
    parts.append("</div></div>")

    parts.append("""
<h2>4. Third-party SOC tools, CrowdStrike, and partner-delivered options</h2>
<div class="answer"><strong>Short answer:</strong> Unit 42 MDR is delivered <strong>on Cortex</strong>. Analysts work natively in the
customer's Cortex XDR or XSIAM console, with no separate third-party SOC tool layered on top. It can <em>use</em> third-party
<strong>data</strong> ingested into Cortex (firewall, cloud and identity logs), but it isn't a managed service for another vendor's
EDR console. For a customer that wants to keep CrowdStrike, there are two routes: <strong>Managed XSIAM</strong>, with CrowdStrike
telemetry ingested, or a <strong>partner MSSP</strong>.<sup class=cite>[1]</sup><sup class=cite>[2]</sup><sup class=cite>[4]</sup><sup class=cite>[17]</sup></div>
""")
    parts.append(table(["Customer situation", "Option", "How it works"], [
        ["On Cortex XDR, wants a managed service", "<strong>Unit 42 MDR</strong>",
         "Cortex XDR Pro plus MDR. Third-party firewall, cloud and identity data can be in scope once ingested into XDR.<sup class=cite>[2]</sup>"],
        ["Keeping CrowdStrike (or another EDR) and willing to adopt XSIAM", "<strong>Unit 42 Managed XSIAM Pro or Premium</strong>",
         "XSIAM ingests CrowdStrike data (for example through the CrowdStrike APIs or Falcon Data Replicator connectors). "
         "Managed XSIAM covers native <em>and third-party EDR</em> telemetry mapped into XSIAM, with full extended response "
         "on third-party sources.<sup class=cite>[4]</sup><sup class=cite>[15]</sup>"],
        ["Wants a VAR or MSSP to run the SOC, possibly multi-vendor", "<strong>Palo Alto Networks MSSP partner</strong>",
         "Accredited MSSPs build their own managed services on Cortex. XSIAM supports MSSP multi-tenant setups, with either "
         "central licensing (the MSSP buys and allocates) or customer-owned licenses paired to the MSSP's main tenant. The "
         "partner sets its own scope, tools, SLAs and pricing.<sup class=cite>[16]</sup><sup class=cite>[17]</sup>"],
        ["Only wants hunting on top of an existing provider", "<strong>Unit 42 MTH</strong>",
         "Hunting and reports on the customer's Cortex data; the existing provider keeps response.<sup class=cite>[3]</sup>"],
    ], center_from=9))
    parts.append(internal(extra.get("third_party", ""), i))

    src = "".join(f'<li><a href="{u}">{t}</a><br><span class="u">{u}</span></li>' for t, u in SOURCES)
    if i:
        src += "".join(f"<li>{t}</li>" for t in extra.get("sources", []))
    parts.append(f'<h2>Sources (public)</h2><ol class="src">{src}</ol>')
    parts.append('<p class="foot">An independent summary of public Palo Alto Networks materials, written in our own words. '
                 'It is not an official Palo Alto Networks document and does not change any service description or contract.</p>')
    title = "Unit 42 Managed Services cheat sheet" + (" (INTERNAL)" if i else "")
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>'
            f'</head><body>{"".join(parts)}</body></html>')


def to_pdf(html, out):
    out = pathlib.Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / "sheet.html"
        src.write_text(html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    print("wrote", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--internal", metavar="BLOCKS.py", help="also build the internal PDF from a blocks file outside the repo")
    a = ap.parse_args()
    to_pdf(build(False), ROOT / "assets/docs/unit42-mdr-cheatsheet.pdf")
    if a.internal:
        f = pathlib.Path(a.internal).resolve()
        if ROOT in f.parents:
            sys.exit("refusing: the internal blocks file must live outside the public repo")
        ns = {}
        exec(f.read_text(encoding="utf-8"), ns)
        to_pdf(build(True, ns["BLOCKS"]), f.parent / "Unit42_MDR_Cheatsheet_INTERNAL.pdf")
