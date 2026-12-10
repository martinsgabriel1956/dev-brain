# Traits e Mixins Não São OOP

> Versão em português, reescrita com palavras próprias, de "Traits and Mixins Are Not OOP", de Yegor Bugayenko, publicado em 7 de março de 2017 no blog yegor256.com.
> Fonte original: https://www.yegor256.com/2017/03/07/traits-and-mixins.html
>
> Não é tradução literal. A licença do repositório do blog (github.com/yegor256/blog, LICENSE.txt) proíbe copiar, modificar ou publicar os arquivos `.md` dos posts. Este arquivo segue a ordem e os argumentos do autor, mas o texto e os exemplos de código foram escritos aqui. Para o texto exato, ler o original.

---

## A tese

Yegor abre sem rodeios: traits e mixins são, para ele, um veneno trazido para a programação orientada a objetos. Ele se apoia no livro *Object Thinking*, de David West, e diz não entender como ainda se chama de orientada a objetos uma linguagem que oferece esses recursos. Os dois nomes mais comuns para a mesma família de recursos são **trait** e **mixin**; o post não se ocupa da diferença entre eles e trata os dois juntos.

## Como funcionam, usando módulos Ruby

O autor usa os módulos de Ruby como implementação de exemplo. O ponto de partida é uma classe simples com um atributo privado:

```ruby
class Livro
  def initialize(titulo)
    @titulo = titulo
  end
end
```

Suponha que `Livro` precise de um procedimento útil, por exemplo deixar cada palavra do título com inicial maiúscula.

### Caminho 1: classe utilitária

O procedimento mora numa classe utilitária com método estático, e `Livro` o chama pelo nome da classe:

```ruby
class Textos
  def self.iniciais_maiusculas(texto)
    texto.split.map(&:capitalize).join(' ')
  end
end

class Livro
  def imprimir
    puts "Título: #{Textos.iniciais_maiusculas(@titulo)}"
  end
end
```

### Caminho 2: o módulo misturado à classe

Para ficar mais "conveniente", o procedimento vai para um módulo que a classe incorpora, e o método passa a ser chamado sem prefixo, como se fosse da própria classe. O post faz isso com `extend`.

Para Yegor, isso só parece bom a quem não entende a diferença entre programação orientada a objetos e métodos estáticos. E, mesmo deixando de lado a pureza de OOP, ele acha a versão menos legível, apesar de mais curta: chamando só `iniciais_maiusculas(@titulo)` não se sabe de onde o método vem, enquanto `Textos.iniciais_maiusculas(@titulo)` diz.

> Nota de verificação (feita nesta wiki, não está no post): em Ruby, `extend` dentro do corpo da classe adiciona os métodos do módulo à **classe** (métodos de classe), não às instâncias. Chamar o método de dentro de um método de instância, como o post faz, gera `NoMethodError`. Testado com o Ruby do sistema em 2026-12-10. Para funcionar como o autor descreve seria preciso `include`. O argumento dele não muda.

### Caminho 3: mixins combinados com `include`

Os mixins mostram a que vieram quando são incluídos e combinados para montar o comportamento da classe. Dois módulos: um devolve o título como está, o outro pega o que já foi produzido e aplica as iniciais maiúsculas, chamando `super`:

```ruby
module Maiusculas
  def to_s
    super.to_s.split.map(&:capitalize).join(' ')
  end
end

module TextoCru
  def to_s
    @titulo
  end
end

class Livro
  def initialize(titulo)
    @titulo = titulo
  end
  include Maiusculas, TextoCru
  def imprimir
    puts "Título: #{self}"
  end
end
```

Sem o `include`, `Livro` imprime o título cru. Com ele, `to_s` é sobrescrito e `imprimir` muda de resultado sem que a classe tenha mudado em mais nada. Dá para empilhar mais um, por exemplo um módulo que abrevia o título para 16 caracteres seguidos de reticências:

```ruby
module Abreviado
  def to_s
    super.to_s.gsub(/^(.{16,}?).*$/m, '\1...')
  end
end

class Livro
  include Abreviado, Maiusculas, TextoCru
end
```

A ordem dos argumentos define a cadeia: `Livro.ancestors` começa com `Livro, Abreviado, Maiusculas, TextoCru`, então `Abreviado#to_s` chama `Maiusculas#to_s`, que chama `TextoCru#to_s`.

## O problema: o mixin enxerga tudo

Repare que os módulos leem `@titulo`, o atributo privado de `Livro`. E não só ele: um mixin tem acesso a **tudo** que existe dentro da classe. Para o autor, mixins são literalmente pedaços de código injetados na classe para torná-la mais poderosa e mais complexa.

Ele coloca o problema na mesma família de outros alvos frequentes do blog: anotações, DTOs, getters e classes utilitárias. Todos, na leitura dele, desmontam o objeto e espalham pedaços de funcionalidade por lugares que o próprio objeto não vê.

No caso dos mixins, a funcionalidade fica no módulo, e o módulo faz suposições sobre a estrutura interna da classe (que existe um `@titulo`, por exemplo). Supõe também que, quando essa estrutura mudar, o programador ainda vai lembrar o que o módulo esperava dela. Essas suposições violam a ideia de encapsulamento. O resultado desse acoplamento forte entre o mixin e a estrutura privada do objeto, segundo ele, é só código difícil de entender e de manter.

## A alternativa: decoradores componíveis

A alternativa óbvia, para Yegor, são os decoradores componíveis (*composable decorators*), tema de um post anterior dele (2015). A ideia, num exemplo escrito aqui em Java:

```java
Titulo titulo = new Abreviado(
  new Maiusculas(
    new TituloDoLivro(livro)
  )
);
```

Cada classe implementa a mesma interface `Titulo`, recebe outro `Titulo` no construtor e só conversa com ele pela interface. Visualmente é parecido com empilhar mixins. A diferença está no que cada peça enxerga: o decorador não vê o interior de quem ele embrulha.

Por isso, diz o autor, decoradores deixam os objetos pequenos e coesos e põem a funcionalidade extra **por cima** deles. Mixins fazem o contrário: deixam o objeto mais complexo e, com isso, menos legível e menos manutenível.

## Conclusão do autor

Yegor fecha repetindo a tese: mixins são veneno, e quem os inventou estava longe de entender a filosofia do design orientado a objetos.

## Links citados no post

- *Object Thinking*, David West (livro)
- Wikipedia: Trait (computer programming); Mixin
- Stack Overflow: "Mixins vs. Traits"
- *Programming Ruby*, capítulo de módulos
- Posts do próprio autor: alternativa OOP a classes utilitárias (2014); o que há de errado com OOP (2016); sete virtudes de um bom objeto (2014); anotações Java são más (2016); DTO (2016); getters e setters são maus (2014); dados nus / encapsulamento (2016); decoradores componíveis (2015)
