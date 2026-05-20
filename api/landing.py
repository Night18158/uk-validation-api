LANDING_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>UK Document Validator API — VAT, NINO, Company Number, UTR Validation</title>
  <meta name="description" content="Free REST API to validate UK VAT numbers, NINO, Company Numbers and UTR. 500 requests/month free. Works in JavaScript, Python, PHP and any language.">
  <meta name="keywords" content="UK VAT validation API, NINO validation, company number validation, UTR validation, validate VAT number JavaScript, validate NINO Python, UK tax ID API">
  <meta property="og:title" content="UK Document Validator API">
  <meta property="og:description" content="Free REST API to validate UK VAT, NINO, Company Number and UTR. 500 req/month free.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://uk-validation-api.vercel.app">
  <link rel="canonical" href="https://uk-validation-api.vercel.app">
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    "name": "UK Document Validator API",
    "description": "REST API for validating UK fiscal and identification documents: VAT, NINO, Company Number and UTR",
    "url": "https://uk-validation-api.vercel.app",
    "applicationCategory": "DeveloperApplication",
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free tier: 500 requests/month"}
  }
  </script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; color: #1a1a2e; line-height: 1.6; }
    a { color: #0066cc; text-decoration: none; }
    a:hover { text-decoration: underline; }
    .hero { background: linear-gradient(135deg, #012169 0%, #C8102E 100%); color: white; padding: 80px 20px; text-align: center; }
    .hero h1 { font-size: 2.8rem; font-weight: 800; margin-bottom: 16px; }
    .hero h1 span { color: #f5f5f5; }
    .hero p { font-size: 1.2rem; color: #e0e0e0; max-width: 600px; margin: 0 auto 32px; }
    .badge { display: inline-block; background: #22c55e; color: white; padding: 4px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: 600; margin-bottom: 24px; }
    .btn { display: inline-block; background: white; color: #012169; padding: 14px 32px; border-radius: 8px; font-weight: 700; font-size: 1rem; margin: 8px; }
    .btn:hover { opacity: 0.9; text-decoration: none; }
    .btn-outline { background: transparent; color: white; border: 2px solid white; }
    .section { padding: 64px 20px; max-width: 960px; margin: 0 auto; }
    .section h2 { font-size: 1.8rem; font-weight: 700; margin-bottom: 32px; text-align: center; }
    .endpoints { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; margin-bottom: 48px; }
    .endpoint { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; text-align: center; }
    .endpoint.new { border-color: #c8aa6e; background: #fffbf0; }
    .method { background: #3b82f6; color: white; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px; display: inline-block; margin-bottom: 8px; }
    .method.gold { background: #c8aa6e; color: #1a1a2e; }
    .path { font-family: monospace; font-size: 0.95rem; font-weight: 600; display: block; margin-bottom: 8px; }
    .endpoint p { font-size: 0.85rem; color: #64748b; }
    .code-block { background: #1e293b; border-radius: 12px; padding: 24px; margin: 16px 0; overflow-x: auto; }
    .code-block pre { color: #e2e8f0; font-family: monospace; font-size: 0.9rem; line-height: 1.6; }
    .response-example { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 12px; padding: 24px; margin: 16px 0; }
    .response-example h4 { color: #166534; font-size: 0.85rem; font-weight: 700; text-transform: uppercase; margin-bottom: 12px; }
    .response-example pre { font-family: monospace; font-size: 0.9rem; }
    .pricing { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 24px; }
    .plan { border: 2px solid #e2e8f0; border-radius: 12px; padding: 32px 24px; text-align: center; }
    .plan.featured { border-color: #012169; position: relative; }
    .plan.featured::before { content: "Recommended"; background: #012169; color: white; font-size: 0.75rem; font-weight: 700; padding: 4px 12px; border-radius: 20px; position: absolute; top: -14px; left: 50%; transform: translateX(-50%); }
    .plan h3 { font-size: 1.2rem; font-weight: 700; margin-bottom: 8px; }
    .plan .price { font-size: 2.5rem; font-weight: 800; }
    .plan .price span { font-size: 1rem; color: #64748b; }
    .plan .requests { color: #64748b; margin: 8px 0 24px; }
    .plan .cta { display: block; background: #012169; color: white; padding: 12px; border-radius: 8px; font-weight: 600; }
    .faq { max-width: 720px; margin: 0 auto; }
    .faq-item { border-bottom: 1px solid #e2e8f0; padding: 24px 0; }
    .faq-item h3 { font-weight: 600; margin-bottom: 8px; }
    .faq-item p { color: #64748b; }

    /* ── Cross-promo ── */
    .crosspromo { background: #f8fafc; border-top: 1px solid #e2e8f0; padding: 56px 20px; text-align: center; }
    .crosspromo-inner { max-width: 640px; margin: 0 auto; }
    .crosspromo-label { font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.07em; color: #94a3b8; margin-bottom: 20px; }
    .crosspromo-card { background: white; border: 2px solid #c8aa6e; border-radius: 16px; padding: 28px 32px; display: flex; align-items: center; gap: 24px; text-align: left; }
    .crosspromo-flag { font-size: 3rem; flex-shrink: 0; line-height: 1; }
    .crosspromo-card h3 { font-size: 1.15rem; font-weight: 700; color: #1a1a2e; margin-bottom: 8px; }
    .crosspromo-card p { color: #64748b; font-size: 0.92rem; margin-bottom: 16px; }
    .crosspromo-btn { display: inline-block; background: #1a1a2e; color: white; padding: 10px 22px; border-radius: 8px; font-weight: 600; font-size: 0.9rem; }
    .crosspromo-btn:hover { opacity: 0.88; text-decoration: none; }
    @media (max-width: 520px) { .crosspromo-card { flex-direction: column; text-align: center; } }

    footer { background: #012169; color: #a0aec0; text-align: center; padding: 32px 20px; font-size: 0.9rem; }
    footer a { color: #f5f5f5; }
    @media (max-width: 640px) { .hero h1 { font-size: 1.8rem; } }
  </style>
</head>
<body>

<!-- ═══════════════ HERO ═══════════════ -->
<section class="hero">
  <div class="badge">Free tier available</div>
  <h1>UK Document <span>Validator API</span></h1>
  <p>Validate VAT numbers, NINO, Company Numbers and UTR with a single API call. Works in any programming language.</p>
  <a href="https://rapidapi.com/Validatorapi/api/uk-document-validator" class="btn">Get Free API Key</a>
  <a href="/docs" class="btn btn-outline">Interactive Docs</a>
</section>

<!-- ═══════════════ ENDPOINTS ═══════════════ -->
<div class="section">
  <h2>5 Endpoints. Everything you need.</h2>
  <div class="endpoints">
    <div class="endpoint new">
      <span class="method gold">GET</span>
      <span class="path">/validate/detect</span>
      <p><strong>Auto-detect.</strong> Pass any document — type is identified automatically.</p>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="path">/validate/vat</span>
      <p>Validate UK VAT numbers using HMRC's mod-97 algorithm. GB prefix optional.</p>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="path">/validate/nino</span>
      <p>Validate National Insurance Numbers. Checks all HMRC invalid prefix rules.</p>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="path">/validate/company</span>
      <p>Validate Companies House numbers. Returns company type: Ltd, PLC, LLP, Scottish...</p>
    </div>
    <div class="endpoint">
      <span class="method">GET</span>
      <span class="path">/validate/utr</span>
      <p>Validate Unique Taxpayer References used for Self Assessment.</p>
    </div>
  </div>

  <h2>Quick Start</h2>
  <div class="code-block">
    <pre><code>import requests

r = requests.get(
    "https://uk-document-validator1.p.rapidapi.com/validate/vat",
    params={"value": "GB123456789"},
    headers={
        "X-RapidAPI-Key": "YOUR_KEY",
        "X-RapidAPI-Host": "uk-document-validator1.p.rapidapi.com"
    }
)
print(r.json())
# {'valid': True, 'type': 'VAT', 'country': 'GB', 'formatted': 'GB123 456 789'}</code></pre>
  </div>

  <div class="response-example">
    <h4>Company Number response example</h4>
    <pre>{
  "input": "SC123456",
  "valid": true,
  "type": "COMPANY_NUMBER",
  "company_type": "Scottish company",
  "formatted": "SC123456"
}</pre>
  </div>
</div>

<!-- ═══════════════ PRICING ═══════════════ -->
<div style="background:#f8fafc; padding: 64px 20px;">
  <div style="max-width:960px; margin:0 auto;">
    <h2 style="font-size:1.8rem; font-weight:700; text-align:center; margin-bottom:32px;">Pricing</h2>
    <div class="pricing">
      <div class="plan">
        <h3>Basic</h3>
        <div class="price">$0<span>/mo</span></div>
        <div class="requests">500 requests / month</div>
        <a href="https://rapidapi.com/Validatorapi/api/uk-document-validator" class="cta">Get Started Free</a>
      </div>
      <div class="plan featured">
        <h3>Pro</h3>
        <div class="price">$9<span>/mo</span></div>
        <div class="requests">15,000 requests / month</div>
        <a href="https://rapidapi.com/Validatorapi/api/uk-document-validator" class="cta">Subscribe</a>
      </div>
      <div class="plan">
        <h3>Ultra</h3>
        <div class="price">$29<span>/mo</span></div>
        <div class="requests">100,000 requests / month</div>
        <a href="https://rapidapi.com/Validatorapi/api/uk-document-validator" class="cta">Subscribe</a>
      </div>
    </div>
  </div>
</div>

<!-- ═══════════════ FAQ ═══════════════ -->
<div class="section">
  <h2>Frequently Asked Questions</h2>
  <div class="faq">
    <div class="faq-item">
      <h3>What is a NINO?</h3>
      <p>A National Insurance Number (NINO) is a unique identifier used in the UK for social security and tax purposes. Format: 2 letters + 6 digits + 1 letter (e.g. AB123456C).</p>
    </div>
    <div class="faq-item">
      <h3>How does UK VAT validation work?</h3>
      <p>UK VAT numbers use an HMRC mod-97 checksum on the first 7 digits. The API implements both the old and new HMRC algorithms automatically.</p>
    </div>
    <div class="faq-item">
      <h3>What company number formats are supported?</h3>
      <p>All formats: standard 8-digit numbers, Scottish (SC), Northern Irish (NI), LLPs (OC), and 15+ other prefixes. The API returns the company type for each.</p>
    </div>
    <div class="faq-item">
      <h3>What is a UTR?</h3>
      <p>A Unique Taxpayer Reference is a 10-digit number issued by HMRC for Self Assessment tax returns. The API validates it using the official checksum algorithm.</p>
    </div>
    <div class="faq-item">
      <h3>Do I need to sign up?</h3>
      <p>Yes, a free RapidAPI account is required. The free tier includes 500 requests/month with no credit card needed.</p>
    </div>
  </div>
</div>

<!-- ═══════════════ CROSS-PROMO: SPAIN ═══════════════ -->
<div class="crosspromo">
  <div class="crosspromo-inner">
    <div class="crosspromo-label">Also available</div>
    <div class="crosspromo-card">
      <div class="crosspromo-flag">🇪🇸</div>
      <div>
        <h3>Spain Document Validator API</h3>
        <p>Need to validate Spanish documents too? NIF, NIE, CIF and IBAN — same free tier, same simple API. Available in English and Spanish.</p>
        <a href="https://spanish-validation-api.vercel.app" class="crosspromo-btn">View Spain Validator →</a>
      </div>
    </div>
  </div>
</div>

<!-- ═══════════════ FOOTER ═══════════════ -->
<footer>
  <p>UK Document Validator API &mdash; <a href="https://rapidapi.com/Validatorapi/api/uk-document-validator">RapidAPI</a> &mdash; <a href="/docs">API Docs</a></p>
</footer>

</body>
</html>"""
