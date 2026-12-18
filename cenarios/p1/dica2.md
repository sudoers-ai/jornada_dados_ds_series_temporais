**O que esta errado**

Numa serie temporal os dias vizinhos se parecem (o peso de hoje puxa o de
amanha). Ao embaralhar, dias quase colados caem metade no treino e metade no
teste: o modelo "ja viu" o vizinho e acerta facil. Isso e **vazamento
temporal**. O teste parece otimo, mas na pratica voce preve o FUTURO, que o
modelo nunca viu.
