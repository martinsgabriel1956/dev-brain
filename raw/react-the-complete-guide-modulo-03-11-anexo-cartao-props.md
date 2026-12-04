# Props

**Mudanças vindas de FORA de um componente (dados passados para dentro do componente)**

## Componente `<AllPosts>`

```jsx
<Post title="My Post Title" />
```

- `title`: nome da "prop".
- `"My Post Title"`: valor da "prop".

## Componente `<Post>`

```jsx
<h1>{props.title}</h1>
```

- `title`: nome da "prop". Tem que bater!
- `props`: argumento passado para a função do componente.

Em componentes baseados em classe, é `this.props...`
