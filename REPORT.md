# Mini Relatórios — Processamento de Imagens

# Mini Relatório M1.1 — Representação, canais e níveis de cinza

1. Qual é a diferença entre resolução espacial e resolução radiométrica?

A resolução espacial está relacionada à quantidade de pixels e ao nível de detalhe da imagem. A resolução radiométrica representa a quantidade de níveis de intensidade que cada pixel pode assumir.

2. Por que a média ponderada produz resultado diferente da média simples?

Porque a média ponderada dá pesos diferentes para cada canal de cor. O verde possui maior peso, seguido do vermelho e do azul, enquanto a média simples considera os três canais igualmente.

3. O que ocorre visualmente quando a quantidade de níveis é reduzida?

A imagem apresenta menos tons disponíveis, ficando com aparência mais simplificada e podendo apresentar regiões com transições menos suaves.

4. Em quais regiões da imagem a perda de informação fica mais evidente?

A perda de informação fica mais evidente em regiões com pequenas variações de intensidade e transições suaves entre tons.

5. Como o tipo e o número de canais da imagem interferem na forma de acessar um pixel?

O tipo e o número de canais determinam a estrutura do pixel. Em uma imagem RGB, o pixel possui três valores `(R, G, B)`. Em uma imagem em tons de cinza, possui apenas um valor de intensidade.

---



# Mini Relatório M1.2 — Transformações de intensidade

1. Qual é a diferença entre brilho e contraste?

No brilho, todos os pixels recebem o mesmo valor de b. Com b = -50, a imagem escureceu, e com b = 50, ficou mais clara. No contraste, os valores são alterados em relação a 128. Com α = 0,5, o contraste diminuiu, e com α = 1,5, aumentou.

2. Em quais testes ocorreu saturação e qual foi o efeito?

A saturação aconteceu quando os valores passaram dos limites da imagem. Esses valores foram ajustados para o limite mais próximo: 0 ou 255.

3. Como o histograma mudou com o brilho?

O brilho alterou a distribuição dos pixels. Com b = -50, houve maior concentração de valores baixos. Com b = 50, houve maior concentração de valores altos.

4. Como o contraste alterou as intensidades?

Com α = 0,5, os valores ficaram mais próximos de 128, diminuindo o contraste. Com α = 1,5, ficaram mais afastados de 128, aumentando o contraste.

5. O que é perdido na limiarização?

A imagem passa a ter somente 0 e 255. Assim, os diferentes tons de cinza são perdidos, junto com alguns detalhes da imagem.

---

# Mini Relatório M1.3 — Convolução e filtragem espacial

1. Qual é a diferença entre uma operação pontual e uma operação de vizinhança?

Na operação pontual, o valor de saída depende apenas do pixel correspondente da imagem de entrada. Na operação de vizinhança, o resultado depende do pixel e dos pixels ao seu redor.

2. Por que kernels normalmente possuem dimensões ímpares?

Porque uma dimensão ímpar permite definir um pixel central no kernel, facilitando o alinhamento com o pixel que está sendo processado.

3. Qual é o efeito de aumentar o tamanho do kernel de média?

Um kernel maior realiza uma suavização mais intensa, reduzindo mais as variações locais e detalhes da imagem. Porém, também aumenta o custo do processamento.

4. Como a estratégia de tratamento de bordas interfere no resultado?

As estratégias determinam como os pixels próximos às bordas são processados. Ao ignorar as bordas, elas podem manter o valor original. Na replicação, os pixels externos são substituídos pelo valor da coordenada válida mais próxima, produzindo resultados diferentes nas regiões periféricas.

5. Por que a resposta bruta do Laplaciano pode conter valores negativos?

Porque o kernel Laplaciano possui coeficientes negativos e positivos. Dependendo da vizinhança, a soma dos valores pode resultar em números menores que zero.

6. Qual é a diferença entre `Gx` e `Gy` no Sobel?

`Gx` responde principalmente a mudanças na direção horizontal, destacando bordas verticais. `Gy` responde principalmente a mudanças na direção vertical, destacando bordas horizontais.

7. Que diferenças são observadas entre `|Gx| + |Gy|` e `sqrt(Gx² + Gy²)`?

`|Gx| + |Gy|` é uma aproximação mais simples e rápida da magnitude do gradiente. Já `sqrt(Gx² + Gy²)` calcula a magnitude euclidiana, representando de forma mais precisa a intensidade do gradiente.