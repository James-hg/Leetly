let csrf = null;
const status = document.querySelector('#status');
const probe = document.querySelector('#probe');
const revoke = document.querySelector('#revoke');
function connected(value) { probe.disabled = !value; revoke.disabled = !value; }
async function post(path, body, token = null) {
  const headers = {'Content-Type': 'application/json'};
  if (token) headers['X-Leetly-CSRF'] = token;
  return fetch(path, {method: 'POST', headers, body: JSON.stringify(body), credentials: 'same-origin'});
}
document.querySelector('#pair').addEventListener('submit', async event => {
  event.preventDefault();
  const input = document.querySelector('#code');
  try {
    const response = await post('/pair', {code: input.value});
    input.value = '';
    if (!response.ok) throw new Error();
    csrf = (await response.json()).csrf;
    connected(true); status.textContent = 'Paired';
  } catch { status.textContent = 'Pairing failed'; }
});
probe.addEventListener('click', async () => {
  try { const response = await post('/probe', {}, csrf); status.textContent = response.ok ? 'Java probe connected' : 'Java probe unavailable'; }
  catch { status.textContent = 'Java probe unavailable'; }
});
revoke.addEventListener('click', async () => {
  try {
    const response = await post('/revoke', {}, csrf);
    if (!response.ok) throw new Error();
    csrf = null; connected(false); status.textContent = 'Disconnected';
  } catch { status.textContent = 'Disconnect could not be confirmed; retry or stop the local server'; }
});
