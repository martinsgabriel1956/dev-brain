# innerHTML: problemas de segurança

Olá, voltamos com um curso JavaScript Ninja, e nós estamos falando sobre o innerHTML, e falando sobre isso nós falamos que ele tem alguns problemas de segurança. E quais são esses problemas de segurança que a gente pode ter com o innerHTML?

## Montando a entrada do usuário

Bom, imagina que você está todo pomposo aguardando a entrada do usuário. Usuário, ele tem um input e marginal. O usuário tem que colocar aqui um input de texto, ou colocar um data de até 5 de arquivo. Queria um pouco tipo texto, pouco criar um botão com um tipo... o local da JSD ele com um botão Enviar. Só um exemplo, é aqui na Vivo, ou colocado. Vou incluir o HTML que é resultado desse muitos bonitos.

Então, basicamente, na tela, o tempo de Mitchel é removido daqui também, pois o limite tem um botão de enviar aqui. Aí que acontece: eu vou fazer com que colocar dentro do formulário que tinha usado o botão. Like Show aqui uma foto ou outra como gatos.

Então, basicamente, tirei o formulário, coloquei um textarea, e o que acontece? Vou colocar aqui, vou deixar com que o que a pessoa entra aqui... vou colocar em teste, não, vou colocar um teste para a pessoa poder digitar. Colocar aqui eu... vou votar aqui lá igual, para o botão poder ficar embaixo. Mais um botão 10 fixo, se você parar um pouquinho, feitos aqui, como mudar a telas para ter que tirar. Vou colocar aqui dez rows. Aumentar a quantidade de linhas e colunas. Colocar 50 colunas, ok.

E ainda editar um texto HTML. Esse texto HTML mas sim incluído na minha mente. Como é que eu vou fazer isso? Então, primeiro eu preciso pegar todo o texto aqui do textarea, e então vou pegar esse elemento aqui. Este é um `document.querySelector`, `data-js`. Ok.

Quando submeteu o formulário, então vou colocar a data de outra forma aqui no subtítulo. Formam uma pilha. O valor desse `document`, `data-js` form. Então pediu, foi pegadinha, peguei até que chego, então não sou demitido forma. Então foi o ponto em que Li se submete, quando submeter o formulário. Eu vou fazer algo, e esse algo que eu vou fazer é chegar aqui antes de fotos para não deixar que a ação de submit padrão submeta o formulário, que vou fazer com que o `.innerHTML` receba o teste. Pronto, value. Ok.

Então, quando eu submeter o formulário, eu vou simplesmente pegado todo o conteúdo value do teste, era o value aqui do textarea, e vou colocar como conteúdo. Ok, vão ver se aqui funciona. Uma moto pegando aqui, colocar um chip no Barradão, enviar. Um veículo que deu aqui o que está dizendo até que isso de Farid. Esqueci de colocar o técnico do moto textarea.

Agora é o mesmo elemento h1, um título. Não fiz uma entrada aqui. Aqui vou fazer flutuar aqui pra ficar do lado bonitinho, de Fórmula, float left. Colocar de forma leve 50 por cento, para ficar do lado do outro. Ok, beleza.

## O HTML digitado é renderizado

Agora está vendo aqui, porque eu estou colocando aqui, tá ficando difícil. Colocar aqui título um termo, e colocar um lugar onde, se eu botar o fora, vai botar um parágrafo aqui. Certo? Ele está colocando o guarda a Temer como o Raul, que agora tem uma grande questão aqui. Você percebe que todo HTML renderizados, certo, tal estilo HTML, e renderizar HTML válido.

Posso colocar, por exemplo, uma imagem aqui, que exceto se eu colocar bem mais que uma imagem que eu separei, sei mais de uma. Vou pegar leve aqui. Vou colocar aqui, vou dar um enviar, e renderizar a imagem bonitinha, que também tá vendo que ele renderizar imagens máquina. Posso colocar aqui como width 100, sem ficar com 100 pixels de largura, era só trezentos, e ela só fica certinho. Então a imagem renderizar aqui.

## onerror numa imagem quebrada

O problema aqui é o seguinte: isso aqui pode gerar esse tipo de problema. Digamos que eu vá... Eu sei, mas vou colocar uma imagem [in]válida. Vou chamar um X ali, que é bem mais embaixo. E o que acontece? Ele vai gerar um erro, porque a imagem não foi encontrada, obviamente. Um 404, dizendo que a imagem... a imagem em X não foi encontrada. Vai dar uma falta. Até aqui, beleza.

Só que você lembra lá que estava escrito que a gente consegue trabalhar com eventos aqui dentro da tag. O que acontece? Eu posso... então ouvi um evento, por exemplo, chamado onerror, por exemplo, e não havendo um erro, eu posso dar um alerta aqui. Então, ou seja, se tiver algum erro na imagem ou no carregamento da imagem, ele vai dar um alert com o valor. Como isso funciona? E olha só: ele deu o alerta aqui.

Então, qual o problema que acontece? Se você aguardar a entrada de um usuário e você pegar essa entrada de usuário e colocar direto na tela, HTML, sem tratar, o usuário vai poder fazer qualquer tipo disso. Clique aqui.

Inclusive, ele não pode fazer um `document.[body.]innerHTML`, por exemplo, igual, passar uma stringzinha em branco ali para poder limpar o HTML. Aqui não pressionou, deixando em branco, mas se ele não funcionasse em branco, eu posso colocar, por exemplo, um ministrinho, por exemplo... não funcionou.

Mas eu poderia fazer praticamente qualquer coisa com o meu documento aqui. Eu poderia, por exemplo, além de alert, eu poderia fazer um i7 de algo escrito, que qualquer um poderia fazer qualquer código JavaScript, ele vai executar aqui. Então você percebeu que aqui lhe dar alguns exemplos, porque algumas coisas ele não aceita, alguma... Alguns métodos ele não aceita. Então ele não aceitou colocar o document em branco. Se eu colocar o `document.body`, onde isso funciona? Aí funcionou.

## A tag script não executa

O que acontece? Eu peguei e simplesmente esperando a entrada de um usuário. Eu esperava que o usuário entrasse com algum código aqui, e o endereço simplesmente com um código HTML. Eu poderia simplesmente colocar um script, que também podia colocar isso que ele foi aqui, e fazer com que o `document.body.innerHTML` seja em branco, e quando eu era só ele não. Nesse caso ele não executou. O que ele fez aqui não diminui. Ele colocou o script, mas ele não executou o documento HTML aqui.

Tem algumas coisas que pode ser que ele não fique, que ele não vai fazer por questões de segurança, que ele não vai executar, que o próprio browser vai bloquear. Só que você percebeu que, no caso da imagem, quando você coloca uma imagem com erro e trata o erro direto aqui na imagem, você consegue, então, fazer as besteiras que o usuário pode fazer, a besteira que quiser.

Nesse caso eu simplesmente estou limpando o conteúdo aqui do body. Mas eu poderia fazer qualquer outra coisa. Eu poderia usar, fazer uma requisição Ajax para alguma coisa, eu poderia deixar isso em segundo plano pra ficar ouvindo o que você está digitando, ou qualquer coisa, ou qualquer coisa que se pode fazer com JavaScript aqui. Eu poderia usar como entrada para poder fazer alguma coisa para destruir o teu site, ou colocar propaganda nele, ou colocar qualquer tipo de coisa, se você tiver pegando essa informação e salvando.

## Trate a entrada, também no back-end

Então, por exemplo, se esperou a entrada do usuário, que ele... e você está usando innerHTML. O usuário pode entrar com um script ou qualquer coisa assim, você vai pegar esse valor e salvar na tua base de dados. E quando você for acessar esse valor, você pode pegar esse valor. Você vai ver que o código script que está aí, ele vai ser executado, e se isso for executado, isso pode gerar, pode causar alguns problemas aí no teu... no teu... no teu site, pode gerar alguns problemas com o teu próprio sistema.

Então é muito perigoso você deixar direto o usuário fazer uma entrada de HTML e você não tratar essa entrada. Então essa entrada precisa ser tratada. Ainda que você trate, não somente no front-end, não trate somente a entrada no front-end. Se essa entrada você vai salvar numa base de dados, trate no back-end também, verifique se não tem script, se não tem algum evento colocado, ou alguma coisa assim, antes de você mostrar esse... se essa entrada do usuário direto na tela, está? Toda a entrada do usuário deve ser validado. Você nunca deve confiar no que o usuário vai entrar no seu site, beleza?

Essa é uma questão de segurança bastante importante que você tem que cuidar do innerHTML. Você pode utilizar tranquilamente, pode usar ele. Ele funciona em qualquer navegador desde o IE6, e ele funciona. Você pode usar ele bem tranquilo e deixe que a entrada seja você, que ele vai fazer uma entrada de dados ali. Se você depender de um usuário fazer a entrada de dados, você tem que cuidar, tratar essa entrada, para não deixar com que nenhum problema aconteça e você não sofra um ataque de XSS, por exemplo.

Então era isso eu queria mostrar sobre a questão de segurança no vídeo. [A] gente vai ver mais um método do DOM que a gente pode também trabalhar, porque funciona mais ou menos no formato do innerHTML, beleza? Do próximo vídeo nós usei.
