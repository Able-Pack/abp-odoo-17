/** Show/hide toggle for the login password field. */
document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('.abp_show_password');
    if (!btn) { return; }
    var input = document.getElementById(btn.getAttribute('aria-controls'));
    if (!input) { return; }
    var show = input.type === 'password';
    input.type = show ? 'text' : 'password';
    btn.textContent = show ? 'Hide' : 'Show';
    btn.setAttribute('aria-pressed', show ? 'true' : 'false');
});
