**Como resolver**

O teste tem de ser sempre o **trecho final** da serie, na ordem do tempo. Com o
`train_test_split`, basta nao embaralhar:

```python
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, shuffle=False)
```

Assim o teste sao os ultimos 20% dos dias, que o modelo nunca viu no treino.
