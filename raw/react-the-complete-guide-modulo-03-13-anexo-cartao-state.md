# State

**Mudanças vindas de DENTRO de um componente**

"state" é um nome de propriedade reservado (e só pode ser definido em componentes baseados em classe!)

## Componente `<SignupForm>`

```jsx
state = {submitted: false}
```

Quaisquer dados à sua escolha!

```jsx
someMethod () { this.setState({submitted: true}) }
```

- Muta o state e dispara o re-render.
- É mesclado com o state original.
