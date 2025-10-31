# Projeto Uber Índia 🚗

<img src="https://github.com/user-attachments/assets/7e7580f7-a11e-445f-b665-30b87467eff7" alt="Gráfico Uber Índia" width="500" />

## Objetivo 🐍
O projeto visa analisar uma amostra de 93.000 corridas feitas na Índia pela plataforma Uber, utilizando o Python como principal ferramenta. Também, queremos
observar o lucro sobre diferentes perspectivas, a fim de expandir nossa visão sobre o que é realmente importante para uma tomada de decisão final. Continuando, 
uma outra importante meta é o mapeamento do comportamento do consumidor, para entender melhor como o nosso público se comporta.
Por fim, existe o propósito de fazer uma conclusão detalhando possíveis ações que possam ser tomadas a partir dos insights apresentados,
chegando ao objetivo final de uma tomada de ação orientada a dados.

## **IC (Intervalo de Confiança)** 🧮
Algumas colunas possuem muitos valores NaNs, umas ultrapassando 30%+ de toda a coluna, por isso, utilizei o IC para estimar o real valor de certos parâmetros. 

## Limpeza dos dados :mag_right:
Sobre os valores NaNs de colunas do tipo númerica, eu transformei eles em 0 já sabendo que não há o valor 0 previamente em nenhuma coluna, portanto, considere o 0
nesse dataset como um valor não informado. Agora, NaNs em colunas do tipo string, foram substituídas pela frase "Não informado".

## Boas práticas :white_check_mark:
Para um código mais limpo, dividi os arquivos .py do projeto entre Main, Gráficos e IC, no Main reside as análises e a chamada de funções, já no arquivo Gráficos 
está as funções que vão gerar os 9 gráficos do projeto e no IC, existe a função que calcula o intervalo de confiança. 
Por fim, deixei uns comentários no código para uma melhor compreensão.



