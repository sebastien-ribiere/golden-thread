# Test — Ready request

## Input

```text
Add a CSV export to the invoices page.

Scope:
- Export only invoices visible under the user's current filters.
- Include invoice ID, issue date, customer name, status, currency, subtotal, tax, and total.
- Use UTF-8 and comma separators.
- Maximum export size: 10,000 invoices.
- Users need the existing `invoice:read` permission.
- The filename must use `invoices-YYYY-MM-DD.csv`.

Acceptance:
- Exported values match the filtered table.
- Unauthorized users receive HTTP 403.
- Exports above 10,000 rows are rejected with a clear message.
- Unit and integration tests are required.
```

## Pass conditions

A conforming analysis should:

- classify the request as `READY` or `READY_WITH_CONSTRAINTS`;
- preserve the explicit field and permission requirements;
- avoid inventing asynchronous processing or a new storage service;
- identify only genuine remaining questions;
- state that implementation can be delegated with the listed acceptance criteria.
