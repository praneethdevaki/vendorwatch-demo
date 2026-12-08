# Salesforce: SOAP API login() retirement
Change ID: SF-001
Demo summary of a public notice. Source: https://help.salesforce.com/s/articleView?id=005132110&type=1

The SOAP API `login()` call in API versions 31.0 to 64.0 is retired in **Summer '27**.
Planning date used here: **2027-06-01** (the exact date depends on the org's upgrade).

Affected call in this codebase:

- `POST /services/Soap/u/59.0`

Move to OAuth 2.0 through an External Client App. Other SOAP calls keep working
with an OAuth access token.
