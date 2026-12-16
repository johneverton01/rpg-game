# RPG de Batalha por Turnos

Simula uma batalha por turnos entre um herói e um inimigo direto no terminal, para praticar orientação a objetos (herança, encapsulamento) em Python puro.

## Como rodar

```bash
git clone <url-do-repo>
cd desafio/rpg
python3 game.py
```

Durante a execução, pressione Enter para avançar o turno e escolha `1` (ataque normal) ou `2` (ataque especial) quando solicitado.

## Stack e decisões

- **Python puro, sem dependências externas (nem `requirements.txt`)**: o jogo só usa `random` da standard library, então um ambiente virtual ou gerenciador de pacotes seria overhead desnecessário para o escopo atual.
- **POO com herança (`Character` → `Hero`/`Enemy`) em vez de funções soltas ou dicionários**: o desafio exige modelar personagens com atributos e comportamentos próprios (habilidade especial do herói, tipo do inimigo), e herança evita duplicar `get_name`, `get_life`, `attack`, etc.
- **Atributos "privados" com name mangling (`__life`, `__ability`) em vez de atributos públicos**: força o acesso via getters (`get_life()`, etc.), reforçando encapsulamento como exercício didático, mesmo em um script pequeno.
- **Interação via `input()`/`print()` no terminal em vez de uma interface gráfica ou web**: o foco do desafio é lógica de jogo e OOP, não UI — uma CLI é a forma mais simples de exercitar e demonstrar isso.
