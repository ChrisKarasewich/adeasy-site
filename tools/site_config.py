# site_config.py: every ID, key and URL the site needs, in one place.
# build-html.py reads this file. Change a value here, re-run the build, and every page picks it up.

SITE = "https://adeasy.com"  # canonical host: apex, no trailing slash (www redirects here)

# Tracking. Leave blank until confirmed; the build then leaves the tag out instead of shipping a placeholder.
GTM_ID = "GTM-TZXK3K4"
GTM_DELAY_MS = 2000  # GTM loads on first interaction, or this long after window load

# Forms
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbzc6USLS7mdMiuKyhLOS18HX9h5bYvDcN-XH3FHYWGKTBF92kO6f1uaWjcdrXmnkXah/exec"
TURNSTILE_SITEKEY = "0x4AAAAAAAhQ_jPX-sZzPdY2"

# Search Console HTML-tag verification (content value only). Blank if verified by DNS.
GSC_VERIFICATION = ""

# Business facts used in schema and llms.txt. Keep identical to the Google Business Profile and LinkedIn.
ORG = {
    "name": "AdEasy",
    "legalName": "AdEasy Inc.",
    "phone": "+1-204-809-4978",
    "phone_display": "204-809-4978",
    "email": "support@adeasy.com",
    "street": "309 McDermot Ave, Unit 230",
    "city": "Winnipeg",
    "region": "MB",
    "postal": "R3A 1T3",
    "country": "CA",
    "founder": "Chris Karasewich",
    "foundingDate": "2013",
    "sameAs": [
        "https://www.linkedin.com/company/itsadeasy",
        "https://www.facebook.com/itsadeasy/",
        "https://www.instagram.com/itsadeasy/",
        "https://www.youtube.com/channel/UCTTRJCenKIkPTxS1tkMbgWQ",
        "https://vimeo.com/itsadeasy",
        "https://maps.google.com/maps?cid=17454972190687433679",  # Google Business Profile
    ],
    "founder_linkedin": "https://www.linkedin.com/in/karasewich",
    "gbp": "https://maps.google.com/maps?cid=17454972190687433679",  # Google Business Profile (schema hasMap)
    # What AdEasy does, in plain terms, for schema knowsAbout (read by search engines and AI assistants)
    "knowsAbout": [
        "Marketing for home-service businesses",
        "Plumbing company marketing",
        "HVAC company marketing",
        "Electrical contractor marketing",
        "Window and door company marketing",
        "Google Ads for contractors",
        "Meta Ads for contractors",
        "Local SEO and Google Business Profile",
        "Call tracking and lead-to-job tracking",
        "Outsourced CMO",
    ],
}

BOOKING_URL = "https://calendly.com/chris_karasewich/discovery-call"
