const state = { data: null };
const $ = (id) => document.getElementById(id);
const number = new Intl.NumberFormat('zh-CN', { maximumFractionDigits: 1 });

document.addEventListener('DOMContentLoaded', async () => {
  state.data = await fetch('data/sample_network.json').then((response) => response.json());
  ['quantity', 'roadFactor', 'railFactor'].forEach((id) => $(id).addEventListener('input', updateLabels));
  $('calculate').addEventListener('click', calculate);
  updateLabels(); calculate();
});

function updateLabels() {
  $('quantityValue').textContent = `${number.format(+$('quantity').value)} t`;
  $('roadValue').textContent = `×${(+$('roadFactor').value).toFixed(2)}`;
  $('railValue').textContent = `×${(+$('railFactor').value).toFixed(2)}`;
}

function calculate() {
  const quantity = +$('quantity').value;
  const factors = { road: +$('roadFactor').value, rail: +$('railFactor').value };
  const rows = state.data.ports.flatMap((port) => {
    const reasons = [];
    if (!port.liquid_ammonia_handling_available) reasons.push('合成样例无液氨能力');
    if (quantity > port.annual_loading_capacity_t) reasons.push('超过合成年能力');
    return port.routes.map((route) => {
      const rate = route.rate_cny_per_tkm * factors[route.mode];
      const unit = route.distance_km * rate + port.port_handling_cost_cny_per_t + port.sea_transport_cost_cny_per_t;
      return { port, route, feasible: !reasons.length, reasons, unit, total: unit * quantity };
    });
  }).sort((a, b) => Number(b.feasible) - Number(a.feasible) || a.total - b.total || a.port.port_id.localeCompare(b.port.port_id) || a.route.mode.localeCompare(b.route.mode));
  const best = rows.find((row) => row.feasible);
  $('recommended').textContent = best ? best.port.port_name : '无可行方案';
  $('route').textContent = best ? `${best.route.mode === 'rail' ? '铁路' : '公路'} · ${number.format(best.route.distance_km)} km · 基础成本最低` : '调整出口规模后重试';
  $('totalCost').textContent = best ? formatMoney(best.total) : '—';
  $('unitCost').textContent = best ? `${number.format(best.unit)} CNY/t` : '—';
  $('rows').innerHTML = rows.map((row) => `<tr><td><strong>${row.port.port_name}</strong></td><td>${row.route.mode === 'rail' ? '铁路' : '公路'}</td><td>${number.format(row.route.distance_km)} km</td><td>${row.feasible ? number.format(row.unit) + ' CNY/t' : '—'}</td><td>${row.feasible ? formatMoney(row.total) : '—'}</td><td>${row.feasible ? '<span class="ok">可行</span>' : `<span class="no">不可行</span><span class="reason">${row.reasons.join('；')}</span>`}</td></tr>`).join('');
  const nearest = [...state.data.ports].sort((a, b) => Math.min(...a.routes.map((r) => r.distance_km)) - Math.min(...b.routes.map((r) => r.distance_km)))[0];
  $('explanation').textContent = `${nearest.port_name}的样例陆运距离最短，但其液氨能力被明确标为不可用，因此先被硬约束排除。${best ? `在剩余可行方案中，${best.port.port_name}的基础运营成本最低。` : ''}`;
}

function formatMoney(value) { return value >= 1e8 ? `${(value / 1e8).toFixed(2)} 亿元` : `${number.format(value / 1e4)} 万元`; }

