# Ilha em Movimento — Community Edition

Plataforma comunitária de mobilidade urbana para São Luís e Grande Ilha, com foco em acessibilidade e transparência dos dados de transporte.

Community transit software for São Luís, Brazil, built around authorized transit data and accessible route exploration.

## Estado atual

Este é um novo núcleo independente, inspirado no projeto Ilha em Movimento original. O código-fonte do site hospedado ainda não foi recuperado. Esta edição inicial não é uma cópia do site nem possui rastreamento GPS ativo.

- Importação local de arquivos GTFS estáticos em ZIP.
- Busca de linhas por número ou nome, sem distinguir acentos.
- Percursos separados pelo identificador de sentido do GTFS.
- Lista ordenada de pontos de parada e favoritos no navegador.
- Servidor local somente leitura, sem dependências externas.

## Como executar

Python 3.11 ou superior.

```bash
git clone https://github.com/caldasdev2/Ilha-em-movimento-.git
cd Ilha-em-movimento-
python server.py --gtfs caminho/arquivo-autorizado.zip
```

Abra http://127.0.0.1:8000. O arquivo GTFS deve conter routes.txt, stops.txt, trips.txt e stop_times.txt. Nenhum arquivo real de São Luís está incluído; obtenha dados de uma fonte autorizada. O painel não funciona sem esse arquivo.

```bash
python -m unittest discover -s tests -v
```

## Próximos passos

1. Recuperar e revisar o código original e confirmar os direitos de uso dos dados de transporte.
2. Validar um conjunto GTFS autorizado da Grande Ilha.
3. Integrar mapas, geometrias de rotas, pontos e terminais.
4. Integrar GTFS-Realtime ou outra fonte autorizada de posições dos veículos, quando disponível.
5. Implementar estimativas de chegada com validação, horários, indicação de dados desatualizados e cobertura por linha.
6. Realizar testes de acessibilidade e usabilidade em dispositivos móveis.

Não são exibidas posições, horários ou previsões fictícias como se fossem reais.

## Licença e colaboração

Código próprio sob licença [MIT](LICENSE). Dados de transporte têm licenças independentes. Consulte a [política de dados](docs/DATA_POLICY.md) e [guia de contribuição](CONTRIBUTING.md).
