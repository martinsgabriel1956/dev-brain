# Resumo: JavaScript de próxima geração

Neste módulo, eu fiz uma breve introdução a alguns recursos centrais de JavaScript de próxima geração, claro, focando nos que você vai ver mais neste curso. Aqui está um resumo rápido!

## let & const

Leia mais sobre `let`: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let

Leia mais sobre `const`: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const

`let` e `const` basicamente substituem `var`. Você usa `let` no lugar de `var`, e `const` no lugar de `var` se você planeja nunca reatribuir essa "variável" (efetivamente transformando-a numa constante, portanto).

## Arrow functions do ES6

Leia mais: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions

Arrow functions são uma forma diferente de criar funções em JavaScript. Além de uma sintaxe mais curta, elas oferecem vantagens quando se trata de manter o escopo da palavra-chave `this` (veja aqui).

A sintaxe da arrow function pode parecer estranha, mas na verdade é simples.

```javascript
function callMe(name) {
    console.log(name);
}
```

que você também poderia escrever como:

```javascript
const callMe = function(name) {
    console.log(name);
}
```

vira:

```javascript
const callMe = (name) => {
    console.log(name);
}
```

**Importante:**

Quando não há **nenhum argumento**, você tem que usar parênteses vazios na declaração da função:

```javascript
const callMe = () => {
    console.log('Max!');
}
```

Quando há **exatamente um argumento**, você pode omitir os parênteses:

```javascript
const callMe = name => {
    console.log(name);
}
```

Quando **só retorna um valor**, você pode usar o seguinte atalho:

```javascript
const returnMe = name => name
```

Isso é igual a:

```javascript
const returnMe = name => {
    return name;
}
```

## Exports & Imports

Em projetos React (e, na verdade, em todos os projetos JavaScript modernos), você divide seu código em vários arquivos JavaScript, os chamados módulos. Você faz isso para manter cada arquivo/módulo focado e gerenciável.

Para ainda acessar funcionalidades em outro arquivo, você precisa de instruções `export` (para disponibilizar) e `import` (para obter acesso).

Você tem dois tipos diferentes de exports: **default** (sem nome) e exports **nomeados**:

**default** => `export default ...;`

**nomeado** => `export const someData = ...;`

Você pode importar **exports default** assim:

`import someNameOfYourChoice from './path/to/file.js';`

Surpreendentemente, `someNameOfYourChoice` fica totalmente a seu critério.

**Exports nomeados** têm que ser importados pelo nome:

`import { someData } from './path/to/file.js';`

Um arquivo só pode conter um default e uma quantidade ilimitada de exports nomeados. Você também pode misturar o único default com qualquer quantidade de exports nomeados num mesmo arquivo.

Ao importar **exports nomeados**, você também pode importar todos os exports nomeados de uma vez, com a seguinte sintaxe:

`import * as upToYou from './path/to/file.js';`

`upToYou` fica, bem, a seu critério, e simplesmente agrupa todas as variáveis/funções exportadas num objeto JavaScript. Por exemplo, se você faz `export const someData = ...` (`/path/to/file.js`), pode acessá-la em `upToYou` assim: `upToYou.someData`.

## Classes

Classes são um recurso que basicamente substitui funções construtoras e protótipos. Você pode definir plantas para objetos JavaScript com elas.

Assim:

```javascript
class Person {
    constructor () {
        this.name = 'Max';
    }
}

const person = new Person();
console.log(person.name); // prints 'Max'
```

No exemplo acima, não só a classe, mas também uma propriedade dessa classe (=> `name`) é definida. A sintaxe que você vê ali é a sintaxe "antiga" para definir propriedades. Em projetos JavaScript modernos (como o usado neste curso), você pode usar a seguinte forma, mais conveniente, de definir propriedades de classe:

```javascript
class Person {
    name = 'Max';
}

const person = new Person();
console.log(person.name); // prints 'Max'
```

Você também pode definir métodos. Ou assim:

```javascript
class Person {
    name = 'Max';
    printMyName () {
        console.log(this.name); // this is required to refer to the class!
    }
}

const person = new Person();
person.printMyName();
```

Ou assim:

```javascript
class Person {
    name = 'Max';
    printMyName = () => {
        console.log(this.name);
    }
}

const person = new Person();
person.printMyName();
```

A segunda abordagem tem a mesma vantagem que todas as arrow functions têm: a palavra-chave `this` não muda sua referência.

Você também pode usar **herança** ao usar classes:

```javascript
class Human {
    species = 'human';
}

class Person extends Human {
    name = 'Max';
    printMyName = () => {
        console.log(this.name);
    }
}

const person = new Person();
person.printMyName();
console.log(person.species); // prints 'human'
```

## Operadores Spread & Rest

Os operadores spread e rest na verdade usam a mesma sintaxe: `...`

Sim, esse é o operador: só três pontos. O uso dele determina se você o está usando como operador spread ou rest.

**Usando o operador spread:**

O operador spread permite puxar elementos para fora de um array (=> separar o array numa lista dos seus elementos) ou puxar as propriedades para fora de um objeto. Aqui estão dois exemplos:

```javascript
const oldArray = [1, 2, 3];
const newArray = [...oldArray, 4, 5]; // This now is [1, 2, 3, 4, 5];
```

Aqui está o operador spread usado num objeto:

```javascript
const oldObject = {
    name: 'Max'
};
const newObject = {
    ...oldObject,
    age: 28
};
```

`newObject` seria então:

```javascript
{
    name: 'Max',
    age: 28
}
```

O operador spread é extremamente útil para clonar arrays e objetos. Como os dois são tipos de referência (e não primitivos), copiá-los com segurança (isto é, evitando mutação futura do original copiado) pode ser complicado. Com o operador spread, você tem uma forma fácil de criar um clone (raso!) do objeto ou array.

## Desestruturação

A desestruturação permite acessar facilmente os valores de arrays ou objetos e atribuí-los a variáveis.

Aqui está um exemplo para um array:

```javascript
const array = [1, 2, 3];
const [a, b] = array;
console.log(a); // prints 1
console.log(b); // prints 2
console.log(array); // prints [1, 2, 3]
```

E aqui para um objeto:

```javascript
const myObj = {
    name: 'Max',
    age: 28
}
const {name} = myObj;
console.log(name); // prints 'Max'
console.log(age); // prints undefined
console.log(myObj); // prints {name: 'Max', age: 28}
```

A desestruturação é muito útil ao trabalhar com argumentos de função. Considere este exemplo:

```javascript
const printName = (personObj) => {
    console.log(personObj.name);
}
printName({name: 'Max', age: 28}); // prints 'Max'
```

Aqui, só queremos imprimir o nome na função, mas passamos um objeto person completo para a função. Claro, isso não é problema, mas nos obriga a chamar personObj.name dentro da nossa função. Podemos condensar este código com desestruturação:

```javascript
const printName = ({name}) => {
    console.log(name);
}
printName({name: 'Max', age: 28}); // prints 'Max')
```

Temos o mesmo resultado de cima, mas economizamos algum código. Com a desestruturação, simplesmente puxamos a propriedade `name` e a guardamos numa variável/argumento chamado `name`, que podemos então usar no corpo da função.
