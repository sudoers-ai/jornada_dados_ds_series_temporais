**O que está errado**

Numa série temporal os dias vizinhos se parecem (o peso de hoje puxa o de
amanhã). Ao embaralhar, dias quase colados caem metade no treino e metade no
teste: o modelo "já viu" o vizinho e acerta fácil. Isso é **vazamento
temporal**. O teste parece ótimo, mas na prática você prevê o FUTURO, que o
modelo nunca viu.
