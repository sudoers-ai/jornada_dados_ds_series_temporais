# Quantos caminhões para a semana que vem?

**De:** Carlos, do Planejamento

> Nas últimas semanas faltou caminhão em alguns dias e sobrou em outros. Não
> quero mais faltar: preciso cobrir **pelo menos 85% dos dias** sem ficar sem
> caminhão. Mas também não quero pagar caminhão vazio à toa. Dá para olhar a
> faixa de incerteza do modelo, ver quantos caminhões cada nível pede, e me
> dizer com quantos eu fecho a semana? O cálculo está em `chamados/s1.py`.

**Está resolvido quando:** a tabela de cada nível bate com o backtest, e a escolha é o nível MAIS BARATO (menos caminhões) cuja cobertura medida chega a 85%.

## Como decidir

1. Abra o `chamados/s1.py`.
2. Para cada nível (70%, 80%, 95%), veja a **cobertura medida** no backtest e **quantos caminhões** a faixa pede para a semana.
3. Escolha o nível mais barato cuja cobertura chega aos 85% da meta.
4. Diga o número de caminhões desse nível.
5. Confira: `make conferir c=s1`

É um trade-off: subir o nível cobre mais dias, mas pede mais caminhões. A meta define onde parar.
