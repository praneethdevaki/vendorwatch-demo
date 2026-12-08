# DealPipe API changelog

## 2026-12-07: v1 deals and persons endpoints are being retired
Change ID: DP-001

The following endpoints stop responding on **2027-01-15**:

- `GET /v1/deals`
- `GET /v1/deals/{id}`
- `POST /v1/persons`
- `PUT /v1/persons/{id}`

Move to the `/v2` equivalents. Offset pagination is replaced by cursor pagination,
and person updates use `PATCH` instead of `PUT`. Custom fields move into a nested
`custom_fields` object.
