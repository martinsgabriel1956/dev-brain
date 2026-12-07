# Curso Java e OO: Introdução à linguagem Java (slides)

Curso Java e OO

Capítulo: Introdução à linguagem Java

http://devsuperior.com.br

Prof. Dr. Nelio Alves

## Entendendo as versões do Java

http://www.oracle.com/technetwork/java/javase

**LTS** - Long Term Support

## Java - contextualização

http://devsuperior.com.br

Prof. Dr. Nelio Alves

### O que é Java?

- Linguagem de programação (regras sintáticas)
- Plataforma de desenvolvimento e execução
    - Bibliotecas (API)
    - Ambientes de execução

### Histórico

- Problemas resolvidos e motivo de seu sucesso:
    - Ponteiros / gerenciamento de memória
    - Portabilidade falha: reescrever parte do código ao mudar de SO
    - Utilização em dispositivos diversos
    - Custo
- Criada pela Sun Microsystems no meio da década de 1990
- Adquirida pela Oracle Corporation em 2010

[Imagem: logotipo do Java]

### Aspectos notáveis

- Código compilado para bytecode e executado em máquina virtual (JVM)
- Portável, segura, robusta
- Roda em vários tipos de dispositivos
- Domina o mercado corporativo desde o fim do século 20
- Padrão Android por muitos anos

[Imagem: tela do instalador do Java ("Status: Instalando o Java") com o banner "3 Billion Devices Run Java" / "Java #1 Development Platform" / ORACLE]

### Edições

- Java ME - Java Micro Edition - dispositivos embarcados e móveis - IoT
    - http://www.oracle.com/technetwork/java/javame
- Java SE - Java Standard Edition - core - desktop e servidores
    - http://www.oracle.com/technetwork/java/javase
- Java EE - Java Enterprise Edition - aplicações corporativas
    - http://www.oracle.com/technetwork/java/javaee

### Plataforma Java SE

- Documentação
    - https://docs.oracle.com/en/java/javase/25/

### Plataforma Java SE

- JVM - Java Virtual Machine
    - Máquina virtual do Java - necessário para executar sistemas Java

### Compilação e interpretação

- Linguagens **compiladas**: C, C++
- Linguagens **interpretadas**: PHP, JavaScript
- Linguagens **pré-compiladas + máquina virtual**: Java, C#

### Diagrama: linguagem compilada

```cpp
#include <iostream>

int main()  {
      double x, y, average;

      cout << "Enter first number: ";
      cin >> x;
      cout << "Enter second number: ";
      cin >> y;
      average = (x + y) / 2.0;
      cout << "Average = " << average << endl;
      return 0;
}
```

O código vai, por três setas, para "compilador 1", "compilador 2" e "compilador 3". Nota: "Talvez haja necessidade de adaptações".

| compilador 1 | compilador 2 | compilador 3 |
| --- | --- | --- |
| Executável p/ Windows | Executável p/ Mac | Executável p/ Linux |
| Windows | Mac OS | Linux |
| Hardware | Hardware | Hardware |

### Diagrama: linguagem interpretada

```php
<?php
    print "Enter first number: ";
    $x = trim(fgets(STDIN));
    print "Enter second number: ";
    $y = trim(fgets(STDIN));
    $average = ($x + $y) / 2;
    print "Average = $average";
?>
```

O mesmo código vai, por três setas, direto para os interpretadores.

| | | |
| --- | --- | --- |
| Interpretador p/ Windows | Interpretador para Mac | Interpretador para Linux |
| Windows | Mac OS | Linux |
| Hardware | Hardware | Hardware |

### Diagrama: pré-compilação + máquina virtual

```java
package course;

import java.util.Scanner;

public class Program {
      public static void main(String[] args) {
            Scanner sc = new Scanner(System.in);
            double x, y, average;
            System.out.print("Enter first number: ");
            x = sc.nextInt();
            System.out.print("Enter second number: ");
            y = sc.nextInt();
            average = (x + y) / 2.0;
            System.out.printf("Average = %.2f%n", average);
            sc.close();
      }
}
```

O código vai, pelo "compilador", para o "Bytecode", sob o rótulo Java Virtual Machine (JVM) "platform agnostic". Do bytecode, três setas.

| | | |
| --- | --- | --- |
| JVM p/ Windows | JVM p/ Mac OS | JVM p/ Linux |
| Windows | Mac OS | Linux |
| Hardware | Hardware | Hardware |

### Modelo de execução

```java
package course;

public class Program {
      public static void main(String[] args) {
            System.out.print("Hello world!");
      }
}
```

Código-fonte → (compilação / compilador) → Bytecode (representação intermediária) → Código de máquina.

Na seta do bytecode para o código de máquina: *Compilação just-in-time (JIT). Mais rápido que a interpretação.* Ao lado: *Máquina Virtual Java JVM*.

## Estrutura de uma aplicação Java

http://devsuperior.com.br

Prof. Dr. Nelio Alves

### Uma aplicação é composta por classes

[Diagrama: dezesseis caixas "Class" espalhadas, em três cores]

### package = agrupamento LÓGICO de classes relacionadas

[Diagrama: as mesmas caixas agrupadas por cor em três pacotes]

- Entities: 6 classes
- Services: 5 classes
- Repositories: 3 classes

### Módulo (Java 9+) = Agrupamento lógico de pacotes relacionados. Runtime = Agrupamento físico

[Diagrama: dois módulos]

- Financial
    - Entities
    - Services
    - Repositories
- Graphics
    - Graphics3D
    - Graphics2D
    - Utilities

### Aplicação = Agrupamento de módulo relacionados

[Diagrama: "Sistema de comércio eletrônico" com quatro módulos sem nome]

## Instalação do Java JDK

http://devsuperior.com.br

Prof. Dr. Nelio Alves

### Acesse o material de apoio

https://github.com/devsuperior/curso-java/blob/main/05-instalacao-jdk.md
