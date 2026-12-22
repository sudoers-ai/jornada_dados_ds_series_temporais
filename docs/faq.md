# ❓ FAQ — os erros mais comuns

> ⬅️ [README principal](../README.md)

**`make: command not found`** — No Linux/Mac, instale o `make`. No Windows, veja
o [guia do Windows](windows.md): os comandos vão no terminal do Ubuntu.

**`Cannot connect to the Docker daemon`** — O Docker não está aberto. No Linux,
`sudo systemctl start docker`; no Windows/Mac, abra o Docker Desktop.

**`a série ainda não foi gerada `** — Rode `make carregar`.

**A porta 9440 está ocupada** — Abra o `.env` e troque `PORTA_JUPYTER=9440` por
outra, ex. `9441`. Rode `make subir` de novo. O endereço passa a ser a nova porta.

**O `make conferir e=N` reprova com um número diferente do esperado** — Algo no
caminho não é o que o roteiro pede. Leia a pista no ❌: ela aponta a etapa.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**O JupyterLab não abre** — `make status`. Espere o container ficar `healthy`.

**Quero recomeçar uma etapa** — `make recomecar e=N` apaga só a sua entrega da
etapa N.

Não resolveu? `make diagnostico` e mande a saída ao instrutor.
