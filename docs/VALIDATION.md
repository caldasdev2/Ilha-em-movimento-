# Registro de validação — 2026-12-13

## Resultado
- Testes automatizados em Python 3.11 e 3.12: aprovados.
- Teste de integração HTTP local: inicialização com GTFS sintético, abertura da interface, busca sem acentos, sequência dos pontos nos dois sentidos e resposta 404.
- Evidência: https://github.com/caldasdev2/Ilha-em-movimento-/actions/runs/49134421291

## Fontes reais
- Portal de dados abertos de São Luís: https://www.saoluis.ma.gov.br/portal/dados-abertos
- SMTT: https://www.saoluis.ma.gov.br/departamentos/smtt
- Meu Ônibus São Luís: https://play.google.com/store/apps/details?id=br.com.m2m.meuonibus.saoluiz
- GTFS público de Belo Horizonte (somente candidato para teste de compatibilidade, não representa São Luís): https://mobilitydatabase.org/feeds/gtfs/mdb-687

Não foi localizado um download GTFS autorizado de São Luís nem uma API pública documentada para GPS em tempo real. A tentativa de baixar o GTFS suplementar de Belo Horizonte no ambiente local falhou na resolução DNS. A presença de um aplicativo de transporte não implica autorização de reutilizar seus dados.

A validação local usa dados sintéticos; não confirma linhas, horários, pontos, mapas, posições de veículos ou previsões reais. Próximo passo: obter dados autorizados da SMTT/MOB ou do provedor e confirmar o direito de uso, a cobertura e a atualização. Não redistribuir catálogos sem verificar licenciamento.
