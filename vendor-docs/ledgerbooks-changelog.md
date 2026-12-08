# LedgerBooks API changelog

## 2026-12-05: Optional memo field on invoices
Change ID: LB-001

`POST /v3/invoices` and `GET /v3/invoices` now support an optional `internal_memo`
field. Existing requests and responses keep working. No action is required.
