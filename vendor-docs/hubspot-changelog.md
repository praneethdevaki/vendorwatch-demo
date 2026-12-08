# HubSpot: v1 OAuth API deprecation
Change ID: HS-001
Demo summary of a public notice. Source: https://developers.hubspot.com/changelog/v1-oauth-api-deprecation

On **2027-02-16** HubSpot deprecates the v1 OAuth API. Affected endpoints include:

- `POST /oauth/v1/token`
- `GET /oauth/v1/access-tokens/{token}`

Move to the date-versioned endpoints (`POST /oauth/2026-03/token` and
`POST /oauth/2026-03/token/introspect`), sending parameters in the request body.
