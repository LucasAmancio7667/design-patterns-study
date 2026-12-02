# design-patterns-study

Hands-on study of design patterns: each pattern is solved first in Java,
then translated to Python.

## About

I created this repository to study design patterns, the problems they
solve and when they are worth applying. For each pattern, the process is:

1. read about the pattern and the problem it solves;
2. solve the book exercise in Java;
3. translate the solution to Python;
4. write down what I learned: the pain, the solution, when to use it and
   when **not** to use it.

The goal is to recognize the pain a pattern solves, not to apply patterns
everywhere.

## Patterns

| # | Pattern | Status |
|---|---|---|
| 01 | [Strategy](01-strategy) | Java and Python |
| 02 | Observer | planned |
| 03 | Decorator | planned |
| 04 | Factory | planned |

## Repository structure

```
01-strategy/
├── README.md        pain, solution, when to use, how to run
├── java/
│   ├── ducks/       duck simulator
│   └── mini_rpg/    characters and weapons
└── python/          duck simulator in Python
```

Each pattern folder has its own README with instructions to run the code.

## Credits

The exercises are based on the book "Use a Cabeça! Padrões de Projeto"
(Head First Design Patterns). This repository does not reproduce the
book's text or images; the READMEs and the code are my own work.