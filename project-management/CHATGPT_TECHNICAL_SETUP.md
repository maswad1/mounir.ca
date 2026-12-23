> **Maintained by:** ChatGPT  
> **Update when:** When verified Namespro, DNS, hosting, or technical decisions change  
> **Last reviewed:** 2026-12-23 (repository metadata and documented setup reviewed; live DNS/deployment not reverified)

# Mounir.ca — Technical setup

## Domain and hosting
- Domain: mounir.ca.
- Registrar/DNS provider: Namespro.ca (confirmed by registrar on 2026-12-13).
- Source repository: https://github.com/maswad1/mounir.ca; branch main.
- Intended hosting: GitHub Pages, deployed from main/root (owner-reported; not independently verified).
- Intended custom domain: mounir.ca (owner-reported).

## DNS configuration — registrar confirmed
Namespro confirmed applying the requested changes on 2026-11-19 (ticket 790545874). Requested GitHub Pages apex A records:
- 185.199.108.153
- 185.199.109.153
- 185.199.110.153
- 185.199.111.153
And www CNAME: maswad1.github.io.

Preserve existing mail/MX and other email-related DNS records. Do not change DNS without authorization. On 2026-12-13, Namespro confirmed four apex A records and one www CNAME associated with GitHub (ticket 790547096), and domain expiry 2033-01-06. The latest reply did not enumerate exact record values or confirm HTTPS. Independent live DNS, GitHub Pages deployment, root/www routing and HTTPS verification remain outstanding. No DNS changes made during this documentation update.

## Implementation
Codex will implement the site. Approved homepage mockup #2 is default; #4 is alternate, sharing all internal pages. Framework/build pipeline and deployed files are not yet established. Codex should prefer `src/` for application code if supported by the framework, with framework-required configuration and `CNAME` at root. Do not move or generate source files until inspecting actual repository contents. Confirm actual repository configuration before updating this section.
