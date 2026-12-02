---
tags: [note, formal-system, formal-language]
---

# Backus-Naur Form (BNF)

> **Backus–Naur Form (BNF)** is a **formal notation** used to describe the **syntactic structure** of programming languages, data formats, and formal languages. It specifies a **context-free grammar** using a set of production rules.

## Formulation

BNF (Backus–Naur Form) is a notation used to formally describe the **syntax of languages**, especially programming languages. In BNF:

- **Non-terminals** are enclosed in angle brackets: `<expr>`, `<term>`, etc.
- **Productions** use `::=` to define rules.
- **Terminals** are literal strings or characters.
- Alternation is expressed with `|`.
- Repetition, option, etc., are not part of strict BNF (they are in EBNF).

Meta-Grammar of BNF (BNF for BNF)

Below is the BNF **meta-grammar** that defines the structure of BNF syntax itself:

```bnf
<bnf>         ::= <rule> | <rule> <bnf>
<rule>        ::= <nonterminal> "::=" <expression>
<expression>  ::= <term> | <term> "|" <expression>
<term>        ::= <factor> | <factor> <term>
<factor>      ::= <nonterminal> | <terminal>
<nonterminal> ::= "<" <identifier> ">"
<terminal>    ::= '"' <character>* '"' | "'" <character>* "'"
<identifier>  ::= <letter> | <letter> <identifier>
<letter>      ::= "A" | "B" | ... | "Z" | "a" | "b" | ... | "z"
<character>   ::= any character except the surrounding quote

```

---

## Case Study

### Arithmetic Grammar

```bnf
<expr> ::= <term> | <term> "+" <expr>
<term> ::= <factor> | <factor> "*" <term>
<factor> ::= <number> | "(" <expr> ")"
<number> ::= "0" | "1" | "2" | ... | "9"

```

## QA

> …

## Related

- [Formal Language](formal-language.md)

## References

- [Backus Naur Form](https://en.wikipedia.org/wiki/Backus%E2%80%93Naur_form)
