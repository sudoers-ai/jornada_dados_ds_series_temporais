# Quantos caminhoes para a semana que vem?

**De:** Carlos, do Planejamento

> Nas ultimas semanas faltou caminhao em alguns dias e sobrou em outros. Nao
> quero mais faltar: preciso cobrir **pelo menos 85% dos dias** sem ficar sem
> caminhao. Mas tambem nao quero pagar caminhao vazio a toa. Da para olhar a
> faixa de incerteza do modelo, ver quantos caminhoes cada nivel pede, e me
> dizer com quantos eu fecho a semana? O calculo esta em `chamados/s1.py`.

**Esta resolvido quando:** a tabela de cada nivel bate com o backtest, e a escolha e o nivel MAIS BARATO (menos caminhoes) cuja cobertura medida chega a 85%.

## Como decidir

1. Abra o `chamados/s1.py`.
2. Para cada nivel (70%, 80%, 95%), veja a **cobertura medida** no backtest e **quantos caminhoes** a faixa pede para a semana.
3. Escolha o nivel mais barato cuja cobertura chega aos 85% da meta.
4. Diga o numero de caminhoes desse nivel.
5. Confira: `make conferir c=s1`

E um trade-off: subir o nivel cobre mais dias, mas pede mais caminhoes. A meta define onde parar.
