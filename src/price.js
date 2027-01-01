// Uses the shared library from https://github.com/ms0-crg-a/was-public
const { rate, rateLabel } = require('@ms0-crg-a/rate');
function price(items) { return items.map((i) => ({ id: i.id, total: rate(String(i.amount)), label: rateLabel(i.amount) })); }
module.exports = { price };
