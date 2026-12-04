# Componentes e JSX

Componentes são o bloco de construção central dos apps React. Na verdade, o React, no seu núcleo, é realmente só uma biblioteca para criar componentes.

Um app React típico, portanto, poderia ser representado como uma árvore de componentes, tendo um componente raiz ("App") e então uma quantidade potencialmente infinita de componentes filhos aninhados.

Cada componente precisa retornar/renderizar algum código JSX; ele define qual código HTML o React deveria renderizar no DOM real no fim.

JSX NÃO é HTML, mas se parece muito com ele. As diferenças podem ser vistas olhando de perto, porém (por exemplo, className no JSX vs class no "HTML normal"). JSX é só açúcar sintático para JavaScript, permitindo que você escreva código meio HTML em vez de chamadas aninhadas a React.createElement(...).

Ao criar componentes, você pode escolher entre duas formas diferentes:

1. Componentes funcionais (também chamados de componentes "de apresentação", "burros" ou "stateless"; mais sobre isso mais tarde no curso) => `const cmp = () => { return <div>some JSX</div> }` (usar arrow functions do ES6 como mostrado aqui é recomendado, mas opcional)
2. Componentes baseados em classe (também chamados de componentes "containers", "inteligentes" ou "stateful") => `class Cmp extends Component { render () { return <div>some JSX</div> } }`

Vamos, claro, mergulhar na diferença ao longo deste curso; você já pode anotar que deveria usar a 1) sempre que possível, porém. É a melhor prática.
