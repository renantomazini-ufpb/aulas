# História das redes neurais

### 1943
Primeiro modelo Neural, Warren Mcculloch e Walter Pitts
Redes Neuras inspirados no cérebro humano. Neurônio composto por três partes: Dentritos, corpo, axônio.

- **Dentritos**: Recebem sinais de outros neurônios
- **Corpo**: Processa informação recebida
- **Axônio**: Transmite o sinal para outros neurônios. Sua ativação depende da força do sinal. Pode ou não passar dependendo de como ele achar a relevância do sinal.

Então os neurônios são combinados em rede, e eles tem diferentes padrões de ativação na rede. Baseado em cérebro humano.

### 1957 
Frank Rosenblatt propõe a versão melhorada, o __Percepton__, associando um peso w para cada entrada x. Os pesos são otimizados de acordo com o problema em questão.

Minsky e Papert destacam que há uma limitação no percepton, que é ele apenas aprender funções lineares, ou seja, de retas.

### 1986

Geoffrey Hinton propõe um método de aprendizado, o __backpropagation__, permitindo que as redes múlticamadas aprendam funções mais complexas, usando XOR.
Definiu-se que é possível aproximar qualquer função com uma rede de múltiplas camadas. Porém não havia como validar na prática, pois na época não tinhamos hardware nem dados para alimentar e executar o grande modelo.

### 2006
Surge o Deep Learning, com hardware robusto e abundância de dados. Permitindo desenvolvimento de soluções para problemas complexos, como classificação de imagens (cs231n.stanford.edu), transferência de estilo e modelos de linguagem.

