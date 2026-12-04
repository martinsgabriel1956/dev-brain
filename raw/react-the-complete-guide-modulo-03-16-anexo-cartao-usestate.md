# State em componentes funcionais

**Mudanças vindas de DENTRO de um componente**

`useState()` retorna um array com exatamente dois elementos:

1. Seu valor de state atual
2. Um método para atualizar seu valor de state

## Componente `<SignupForm>`

```jsx
const [someState, setSomeState] = useState('anything')
```

Quaisquer dados à sua escolha, podem ser um objeto, um array, uma string etc.!

```jsx
const someFunction = () => { setSomeState('new state') }
```

- Muta o state e dispara o re-render.
- Substitui o state antigo (SEM mescla automática)!

Disponível em versões do React >16.8
