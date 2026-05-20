# Twitter/X Thread — UK Document Validator

## Thread 1 — Educational (VAT algorithm)

1/ Did you know UK VAT validation uses a mod-97 algorithm?

Here's how HMRC's checksum works in Python: 🧵

2/ Take digits 1-7, multiply by weights 8,7,6,5,4,3,2, sum them.
The last 2 digits should equal: 97 - (sum % 97)

3/ But there's a catch — HMRC has TWO valid algorithms.
If the first check fails, also try: 97 - ((sum + 55) % 97)

Most implementations miss this and reject valid VAT numbers.

4/ NINO has no checksum but 15+ invalid prefix rules.
UTR uses a different checksum: weights 2,1,9,8,7,6,5,4,3,2.
Company numbers have 15+ prefix formats (SC, NI, OC, FC...).

5/ Built a free API that handles all of these:
https://rapidapi.com/Validatorapi/api/uk-document-validator

500 req/month free. Works in any language.

---

## Hashtags
#webdev #python #api #uk #fintech #hmrc
