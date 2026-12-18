**Como resolver**

O teste tem de ser sempre o **trecho final** da série, na ordem do tempo. Com o
`train_test_split`, basta não embaralhar:

```python
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, shuffle=False)
```

Assim o teste são os últimos 20% dos dias, que o modelo nunca viu no treino.
