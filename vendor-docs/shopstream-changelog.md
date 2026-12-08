# ShopStream API changelog

## 2026-12-03: Order and inventory IDs become strings
Change ID: SS-001

From **2027-03-01**, `id` fields returned by `GET /2025-01/orders` and accepted by
`PUT /2025-01/inventory/{id}` change from integer to string. Integrations that
validate or store these as numbers will fail.
