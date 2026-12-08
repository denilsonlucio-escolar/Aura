document.addEventListener('DOMContentLoaded', function () {
    const senha = document.getElementById('password');
    const botao = document.querySelector('.mostrar-senha');

    if (!senha || !botao) return;

    botao.addEventListener('click', function () {
        const mostrar = senha.type === 'password';

        senha.type = mostrar ? 'text' : 'password';

        botao.setAttribute('aria-label', mostrar ? 'Ocultar senha' : 'Mostrar senha');
        botao.setAttribute('aria-pressed', String(mostrar));
    });
});