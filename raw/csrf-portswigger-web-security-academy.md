---
title: "Cross-site request forgery (CSRF)"
author: "PortSwigger (Web Security Academy)"
source_url: "https://portswigger.net/web-security/csrf"
date_published: ""
date_ingested: 2026-12-11
note: "Tradução para PT-BR da página de tópico da Web Security Academy (PortSwigger), sem autor nomeado nem data de publicação no HTML. Texto buscado via curl direto no HTML para preservar o conteúdo exato; navegação, barra lateral e rodapé removidos. Blocos de código mantidos em inglês. Para o texto exato em inglês, consultar a source_url."
---

# Cross-site request forgery (CSRF)

Nesta seção, vamos explicar o que é cross-site request forgery, descrever alguns exemplos de vulnerabilidades CSRF comuns e explicar como prevenir ataques CSRF.

## O que é CSRF?

Cross-site request forgery (também conhecido como CSRF) é uma vulnerabilidade de segurança web que permite a um atacante induzir usuários a realizar ações que eles não pretendem realizar. Ela permite ao atacante contornar parcialmente a same origin policy, que foi projetada para impedir que sites diferentes interfiram uns nos outros.

### Labs

Se você já conhece os conceitos básicos por trás das vulnerabilidades CSRF e só quer praticar a exploração delas em alvos realistas e deliberadamente vulneráveis, pode acessar todos os labs deste tópico pelo link abaixo.

- [Ver todos os labs de CSRF](https://portswigger.net/web-security/all-labs#cross-site-request-forgery-csrf)

## Qual é o impacto de um ataque CSRF?

Num ataque CSRF bem-sucedido, o atacante faz com que o usuário vítima execute uma ação sem querer. Por exemplo, pode ser trocar o endereço de e-mail da conta, trocar a senha ou fazer uma transferência de fundos. Dependendo da natureza da ação, o atacante pode conseguir controle total sobre a conta do usuário. Se o usuário comprometido tiver um papel privilegiado dentro da aplicação, o atacante pode conseguir controle total de todos os dados e funcionalidades da aplicação.

## Como o CSRF funciona?

Para que um ataque CSRF seja possível, três condições-chave precisam estar presentes:

- **Uma ação relevante.** Existe uma ação dentro da aplicação que o atacante tem motivo para induzir. Pode ser uma ação privilegiada (como modificar permissões de outros usuários) ou qualquer ação sobre dados específicos do usuário (como trocar a própria senha).
- **Tratamento de sessão baseado em cookie.** Realizar a ação envolve emitir uma ou mais requisições HTTP, e a aplicação depende apenas de cookies de sessão para identificar o usuário que fez as requisições. Não há nenhum outro mecanismo para rastrear sessões ou validar requisições do usuário.
- **Nenhum parâmetro de requisição imprevisível.** As requisições que realizam a ação não contêm nenhum parâmetro cujo valor o atacante não consiga determinar ou adivinhar. Por exemplo, ao fazer um usuário trocar a senha, a função não é vulnerável se o atacante precisar saber o valor da senha atual.

Por exemplo, suponha que uma aplicação tenha uma função que permite ao usuário trocar o endereço de e-mail da conta. Quando um usuário realiza essa ação, ele faz uma requisição HTTP como a seguinte:

```http
POST /email/change HTTP/1.1
Host: vulnerable-website.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 30
Cookie: session=yvthwsztyeQkAPzeQ5gHgTvlyxHfsAfE

email=wiener@normal-user.com
```

Isso atende às condições necessárias para CSRF:

- A ação de trocar o endereço de e-mail da conta de um usuário interessa ao atacante. Depois dessa ação, o atacante normalmente consegue disparar uma redefinição de senha e tomar controle total da conta do usuário.
- A aplicação usa um cookie de sessão para identificar qual usuário emitiu a requisição. Não há outros tokens ou mecanismos para rastrear as sessões dos usuários.
- O atacante consegue determinar facilmente os valores dos parâmetros de requisição necessários para realizar a ação.

Com essas condições presentes, o atacante pode construir uma página web contendo o seguinte HTML:

```html
<html>
    <body>
        <form action="https://vulnerable-website.com/email/change" method="POST">
            <input type="hidden" name="email" value="pwned@evil-user.net" />
        </form>
        <script>
            document.forms[0].submit();
        </script>
    </body>
</html>
```

Se um usuário vítima visitar a página do atacante, acontece o seguinte:

- A página do atacante dispara uma requisição HTTP para o site vulnerável.
- Se o usuário estiver logado no site vulnerável, o navegador dele inclui automaticamente o cookie de sessão na requisição (supondo que [cookies SameSite](https://portswigger.net/web-security/csrf#common-defences-against-csrf) não estejam sendo usados).
- O site vulnerável processa a requisição normalmente, trata-a como feita pelo usuário vítima e troca o endereço de e-mail dele.

### Nota

Embora o CSRF seja normalmente descrito em relação ao tratamento de sessão baseado em cookie, ele também surge em outros contextos em que a aplicação adiciona automaticamente alguma credencial do usuário às requisições, como autenticação HTTP Basic e autenticação baseada em certificado.

## Como construir um ataque CSRF

Criar manualmente o HTML necessário para um exploit CSRF pode ser trabalhoso, especialmente quando a requisição desejada tem muitos parâmetros ou há outras peculiaridades na requisição. A forma mais fácil de construir um exploit CSRF é usar o [CSRF PoC generator](https://portswigger.net/burp/documentation/desktop/tools/engagement-tools/generate-csrf-poc) embutido no Burp Suite Professional:

- Selecione, em qualquer lugar do Burp Suite Professional, uma requisição que você queira testar ou explorar.
- No menu de contexto do botão direito, selecione Engagement tools / Generate CSRF PoC.
- O Burp Suite gera um HTML que dispara a requisição selecionada (sem os cookies, que serão adicionados automaticamente pelo navegador da vítima).
- Você pode ajustar várias opções do CSRF PoC generator para refinar aspectos do ataque. Pode ser preciso fazer isso em algumas situações incomuns, para lidar com características peculiares das requisições.
- Copie o HTML gerado para uma página web, abra-a num navegador logado no site vulnerável e teste se a requisição pretendida é emitida com sucesso e se a ação desejada acontece.

## Como entregar um exploit CSRF

Os mecanismos de entrega de ataques de cross-site request forgery são essencialmente os mesmos do XSS refletido. Normalmente, o atacante coloca o HTML malicioso num site que controla e então induz as vítimas a visitar esse site. Isso pode ser feito passando ao usuário um link para o site, por e-mail ou mensagem em rede social. Ou, se o ataque for colocado num site popular (por exemplo, num comentário de usuário), o atacante pode simplesmente esperar que os usuários visitem o site.

Note que alguns exploits CSRF simples usam o método GET e podem ser totalmente autocontidos numa única URL do site vulnerável. Nessa situação, o atacante pode não precisar de um site externo e pode passar diretamente às vítimas uma URL maliciosa no domínio vulnerável. No exemplo anterior, se a requisição de troca de e-mail puder ser feita com o método GET, um ataque autocontido ficaria assim:

```html
<img src="https://vulnerable-website.com/email/change?email=pwned@evil-user.net">
```

### Leia mais

- [XSS vs CSRF](https://portswigger.net/web-security/csrf/xss-vs-csrf)

## Defesas comuns contra CSRF

Hoje em dia, encontrar e explorar com sucesso vulnerabilidades CSRF muitas vezes envolve contornar medidas anti-CSRF implantadas pelo site alvo, pelo navegador da vítima ou por ambos. As defesas mais comuns que você vai encontrar são as seguintes:

- **Tokens CSRF** — Um token CSRF é um valor único, secreto e imprevisível, gerado pela aplicação do lado do servidor e compartilhado com o cliente. Ao tentar realizar uma ação sensível, como enviar um formulário, o cliente precisa incluir o token CSRF correto na requisição. Isso torna muito difícil para um atacante construir uma requisição válida em nome da vítima.
- **Cookies SameSite** — SameSite é um mecanismo de segurança do navegador que determina quando os cookies de um site são incluídos em requisições originadas de outros sites. Como requisições que realizam ações sensíveis normalmente exigem um cookie de sessão autenticado, as restrições SameSite adequadas podem impedir que um atacante dispare essas ações a partir de outro site. Desde 2021, o Chrome aplica restrições SameSite `Lax` por padrão. Como esse é o padrão proposto, esperamos que outros navegadores importantes adotem esse comportamento no futuro.
- **Validação baseada em Referer** — Algumas aplicações usam o cabeçalho HTTP Referer para tentar se defender de ataques CSRF, normalmente verificando se a requisição se originou do próprio domínio da aplicação. Isso costuma ser menos eficaz que a validação de token CSRF.

Para uma descrição mais detalhada de cada uma dessas defesas, e de como elas podem ser contornadas, confira os materiais a seguir. Eles incluem labs interativos que permitem praticar o que você aprendeu em alvos realistas e deliberadamente vulneráveis.

### Leia mais

- [LABS Contornando a validação de token CSRF](https://portswigger.net/web-security/csrf/bypassing-token-validation)
- [LABS Contornando restrições de cookie SameSite](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions)
- [LABS Contornando defesas CSRF baseadas em Referer](https://portswigger.net/web-security/csrf/bypassing-referer-based-defenses)

Para detalhes sobre como implementar corretamente essas defesas e evitar alguns desses problemas nos seus próprios sites, veja [Como prevenir vulnerabilidades CSRF](https://portswigger.net/web-security/csrf/preventing).
