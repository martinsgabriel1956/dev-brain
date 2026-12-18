# Sete Virtudes de um Bom Objeto

> Versão em português, reescrita com palavras próprias, de "Seven Virtues of a Good Object", de Yegor Bugayenko, publicado em 20 de novembro de 2014 no blog yegor256.com, com uma atualização do autor em abril de 2017.
> Fonte original: https://www.yegor256.com/2014/11/20/seven-virtues-of-good-object.html
>
> Não é tradução literal. A licença do repositório do blog (github.com/yegor256/blog, LICENSE.txt) proíbe copiar, modificar ou publicar os arquivos `.md` dos posts. Este arquivo segue a ordem e os argumentos do autor, mas o texto e os exemplos de código foram escritos aqui. Para o texto exato, ler o original.

---

## O ponto de partida

O post abre discordando de uma frase de Martin Fowler, em [InversionOfControl](https://martinfowler.com/bliki/InversionOfControl.html), que descreve uma biblioteca como um conjunto de funções, hoje em geral organizadas em classes. Para Yegor, esse é um engano muito comum: classe não serve para arrumar funções, e objeto não é estrutura de dados.

O que seria, então, um objeto de verdade? Ele reconhece que o assunto é polêmico, que não é ciência exata e que há muitas opiniões. O que segue é a lista dele.

## Classe e objeto

A classe é o lugar onde os objetos nascem. Cabe a ela construí-los quando alguém pede e destruí-los quando não servem mais. Ela sabe que aparência e que comportamento os filhos devem ter, ou seja, quais contratos eles cumprem.

O autor recusa a definição de classe como "molde de objetos", citando a Wikipédia como exemplo. O molde é passivo: sugere que um terceiro o pega e fabrica o objeto. Tecnicamente pode até ser assim, mas, no conceito, só existem a classe e seus filhos. A sintaxe do Ruby, em que se pede `new` à própria classe, expressa isso melhor que a de Java ou C++.

Depois de nascer, o objeto vive por conta própria. Não deveria saber quem o construiu nem quantos irmãos tem. Por isso o autor considera reflexão (*reflection*) uma péssima ideia.

## 1. Ele existe na vida real

Um objeto é um organismo vivo e deve ser tratado como gente, ou como um bicho de estimação: tem ciclo de vida, comportamento e hábitos próprios.

Funcionário, departamento, requisição HTTP, tabela do MySQL, linha de um arquivo e o próprio arquivo são bons objetos, porque existem mesmo com o programa desligado. O objeto é o **representante** dessa criatura diante dos outros objetos. Sem criatura, não há objeto.

E um arquivo, não é virtual também? O autor refina: "vida real" é tudo que existe fora do escopo do programa em que o objeto mora. O arquivo em disco está fora, então pode ter um representante dentro.

Controller, parser, filtro, validador, service locator, singleton e factory não passam no teste. Foram inventados só para amarrar outros objetos e não representam ninguém. Para ele, a maior parte dos padrões do GoF é antipadrão. Alguns se salvam com outro nome: um parser de XML pode virar um "XML que se deixa analisar" e passar a representar o documento que está lá fora.

A pergunta a fazer sempre: que entidade real está por trás deste objeto? Se não houver resposta, é hora de refatorar.

## 2. Ele trabalha por contrato

O bom objeto é contratado porque cumpre o contrato, não por méritos pessoais. Do outro lado, quem contrata não deve discriminar pela classe de origem: qualquer objeto que cumpra o combinado serve.

Se preciso mostrar uma foto, não me importa se os bytes vêm do disco, de uma requisição ou de um serviço de nuvem. Só preciso disto:

```java
interface Conteudo {
    byte[] bytes();
}
```

A regra: **todo método público de um bom objeto implementa um método de uma interface**. Método público fora de qualquer interface é sinal de mau projeto.

Há dois motivos práticos. Sem contrato, o objeto não pode ser trocado por um mock num teste unitário. E sem contrato ele não pode ser estendido por decoração.

## 3. Ele é único

Um bom objeto sempre encapsula algo que o distingue. Se não encapsula nada, pode ter clones idênticos, o que o autor considera ruim. Este sensor tem o endereço fixo dentro dele, então qualquer instância equivale a qualquer outra:

```java
class SensorFixo implements Temperatura {
    private final String endereco = "http://localhost/sensor";

    @Override
    public int graus() {
        return new Leitura(this.endereco).valor();
    }
}
```

Classe utilitária, só com métodos estáticos, nem chega a produzir objetos. Para o autor ela não tem nenhuma das virtudes desta lista e não merece o nome de classe; só existe porque os criadores das linguagens permitiram método estático.

## 4. Ele é imutável

O estado encapsulado nunca muda. O objeto representa uma entidade, e essa entidade tem de ser a mesma do início ao fim da vida dele; trocar de representado é uma traição.

Imutável não quer dizer que os métodos devolvem sempre o mesmo valor. O objeto pode ser bem dinâmico:

```java
final class Sensor implements Temperatura {
    private final String endereco;

    Sensor(String endereco) {
        this.endereco = endereco;
    }

    @Override
    public int graus() {
        return new Leitura(this.endereco).valor();
    }
}
```

`graus()` muda ao longo do dia, mas o sensor aponta sempre para o mesmo endereço.

As vantagens que o autor lista, remetendo a [outro post dele](https://www.yegor256.com/2014/06/09/objects-should-be-immutable.html): objetos imutáveis são mais simples de construir, testar e usar; quando a imutabilidade é verdadeira, são sempre seguros entre threads; evitam acoplamento temporal; são usados sem efeito colateral, o que dispensa cópias defensivas; falham de forma atômica; são bem mais fáceis de pôr em cache; e evitam referências nulas.

A consequência é não ter setters. Um `setEndereco()` faria o sensor trair quem ele representa. De quebra, a imutabilidade força um projeto mais coeso e compreensível.

## 5. A classe dele não tem nada estático

Método estático é comportamento da classe, não do objeto. Contar palavras deve ser algo que cada texto sabe fazer sobre si:

```java
final class Artigo implements Contavel {
    private final String corpo;

    Artigo(String corpo) {
        this.corpo = corpo;
    }

    @Override
    public int palavras() {
        return this.corpo.split("\\s+").length;
    }
}
```

O erro seria isto, que é a classe utilitária, popular em quase toda linguagem OO:

```java
// Não faça
class Textos {
    public static int palavras(String corpo) {
        return corpo.split("\\s+").length;
    }
}
```

Por que seria errado ter classes e objetos, os dois, como cidadãos de primeira classe? A resposta do autor é a **decomposição**. A força da OOP está em usar objetos para dividir o escopo: o objeto que crio dentro de um método é uma variável local, dedicada à minha tarefa e isolada das outras. A classe com métodos estáticos é sempre uma variável global, onde quer que eu a use, e não consigo isolar minha interação com ela.

Ele acrescenta duas desvantagens práticas:

- Não dá para trocar um método estático por mock, a não ser com PowerMock, que ele usou uma vez e descreve como a pior decisão possível num projeto Java.
- Métodos estáticos não seriam seguros entre threads "por definição", porque sempre lidariam com variáveis estáticas, visíveis a todas as threads.

A recomendação é reescrever todo método estático público assim que aparecer. Variáveis estáticas, para ele, são tão ruins que nem precisam de argumento.

## 6. O nome dele não é um cargo

O nome diz o que o objeto **é**, não o que ele **faz**. Na vida real dizemos livro, não agregador de páginas; copo, não segurador de água. "Impressora" e "computador" são exceções, segundo a piada do autor, inventadas há pouco por gente que não leu o post.

Bons nomes: maçã, arquivo, série de requisições HTTP, socket, documento XML, lista de usuários, expressão regular, inteiro, tabela do PostgreSQL. O teste é conseguir **desenhar** a coisa. Maus nomes: leitor de arquivo, analisador de texto, validador de URL, impressor de XML, service locator, singleton, executor de scripts. Em inglês, a regra prática é evitar os nomes terminados em "-er".

Qual a alternativa a um leitor de arquivo? Já existe o arquivo, mas ele não sabe ler o próprio conteúdo. Queremos um mais capaz. O que ele é? Um arquivo com dados. O nome sai daí, e não do verbo "ler".

## 7. A classe dele é final ou abstrata

Classe final não aceita herança. Classe abstrata não aceita instâncias. A primeira diz: você não me quebra, sou uma caixa-preta. A segunda diz: já estou incompleta, termine-me antes de usar. Não há meio-termo.

Digamos que eu queira um sensor que recuse leituras absurdas. O caminho tradicional é herdar e sobrescrever:

```java
class SensorValidado extends SensorHerdavel {
    SensorValidado(String endereco) {
        super(endereco);
    }

    @Override
    public int graus() {
        int graus = super.graus();
        if (graus > 100) {
            throw new IllegalStateException("leitura absurda");
        }
        return graus;
    }
}
```

O problema: ao sobrescrever `graus()`, todos os métodos do pai que o chamam passam a usar a versão nova. É injetar código dentro da classe dos outros e arriscar quebrar a lógica inteira dela.

Com a classe final, a saída é decorar:

```java
final class TemperaturaValidada implements Temperatura {
    private final Temperatura origem;

    TemperaturaValidada(Temperatura origem) {
        this.origem = origem;
    }

    @Override
    public int graus() {
        int graus = this.origem.graus();
        if (graus > 100) {
            throw new IllegalStateException("leitura absurda");
        }
        return graus;
    }
}
```

A classe nova implementa a mesma interface, recebe o objeto original pelo construtor e nunca toca no interior dele. Sem `final`, qualquer um, inclusive o próprio autor da classe, pode estendê-la e ofendê-la. Daí a frase dele de que classe sem `final` é mau projeto.

A classe abstrata é o caso oposto. Ela admite que está incompleta e marca, com métodos abstratos, os únicos lugares onde aceita código de fora; o resto fica protegido com `final`:

```java
abstract class TemperaturaConferida implements Temperatura {
    private final Temperatura origem;

    TemperaturaConferida(Temperatura origem) {
        this.origem = origem;
    }

    @Override
    public final int graus() {
        int graus = this.origem.graus();
        if (!this.valida(graus)) {
            throw new IllegalStateException("leitura absurda");
        }
        return graus;
    }

    protected abstract boolean valida(int graus);
}
```

Aqui a herança não ofende ninguém, porque a classe se preparou para ela.

**Atualização de abril de 2017:** o autor acrescenta que, para quem também considera ruim a herança de implementação, todas as classes devem ser finais.
