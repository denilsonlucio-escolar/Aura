
document.addEventListener('DOMContentLoaded', function () {

    const campoCep = document.getElementById('cep');
    const campoRua = document.getElementById('rua');
    const campoBairro = document.getElementById('bairro');
    const campoCidade = document.getElementById('cidade');
    const campoEstado = document.getElementById('estado');

    if (!campoCep) {
        console.error('Campo CEP não encontrado!');
        return;
    }

    campoCep.addEventListener('input', async function () {

        // Remove tudo que não for número
        let cep = campoCep.value.replace(/\D/g, '');

        // Limita a 8 números
        cep = cep.substring(0, 8);

        // Adiciona o hífen automaticamente
        if (cep.length > 5) {
            campoCep.value = cep.substring(0, 5) + '-' + cep.substring(5);
        } else {
            campoCep.value = cep;
        }

        // Consulta somente quando completar 8 números
        if (cep.length !== 8) return;

        try {
            console.log('Consultando CEP:', cep);

            const resposta = await fetch(
                `https://viacep.com.br/ws/${cep}/json/`
            );

            if (!resposta.ok) {
                throw new Error('Erro na consulta ao ViaCEP.');
            }

            const dados = await resposta.json();

            if (dados.erro) {
                console.warn('CEP não encontrado.');
                return;
            }

            campoRua.value = dados.logradouro || '';
            campoBairro.value = dados.bairro || '';
            campoCidade.value = dados.localidade || '';
            campoEstado.value = dados.uf || '';

            console.log('Endereço preenchido com sucesso!');

        } catch (erro) {
            console.error('Erro ao consultar ViaCEP:', erro);
        }

    });

});
