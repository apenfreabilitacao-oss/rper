function analisarArtigo() {
    const tipologia = document.getElementById('tipoArtigo').value;
    const feedback = document.getElementById('resultadoAnalise');
    
    // Simulação de resposta baseada nas fontes [15, 16]
    feedback.innerHTML = `
        <div class="status-box conforme">
            <strong>✓ Autoria:</strong> Identificadores ORCID detetados para todos os autores.
        </div>
        <div class="status-box erro">
            <strong>✗ Metadados:</strong> Não foram detetados os Descritores nos 3 idiomas (PT, EN, ES).
        </div>
        <div class="status-box erro">
            <strong>✗ Metodologia:</strong> Falta referir o instrumento Equator Network (ex: STROBE).
        </div>
    `;
}
