# Billing app

Invoice app for the owner's three online stores (Animal Vet Online, Animal Feed Care, Veterinary Care Online).
Live page: https://claude.ai/artifact/Fg6EDYNzG5wLnfFAXeQzHP (its database holds products, customers, stores, counters, bills).

- `index.html`: the whole app. Republish it to the same artifact after a change; saved data stays.
- `test.js`: `node billing-app/test.js <out dir>` runs the main flows with a stand-in database.
- Invoice rules from the owner: navy for every store, "Online Store" under the name, INVOICE at the top right,
  no product photos, no discount or advance lines, Subtotal and Delivery only when there is a delivery charge.
- App and invoice text is in English (owner, 2026-12-31). "Full payment received" adds Paid, Balance Rs 0 and a green PAID stamp with the date.
