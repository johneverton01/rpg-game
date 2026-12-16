import random
# Personage: class main
# Heroi: contralado pelo usuario
# Inimigo: adversario do usuario 

class Character:
  def __init__(self, name, life, level) -> None:
    self.__name = name
    self.__life = life
    self.__level = level

  def get_name(self):
    return self.__name

  def get_life(self):
    return self.__life

  def get_level(self):
    return self.__level

  def show_details(self):
    return f"Nome: {self.get_name()}\nVida: {self.get_life()}\nNível: {self.get_level()}"

  def receive_an_attack(self, damage):
      self.__life -= damage
      if self.__life <= 0:
        self.__life = 0

  def attack(self, target):
    damage = random.randint(self.get_level() * 2, self.get_level() * 4) 
    target.receive_an_attack(damage)
    print(f"{self.get_name()} atacou {target.get_name()} e causou {damage} de dano!")

  
class Hero(Character):
  def __init__(self, name, life, level, ability):
    super().__init__(name, life, level)
    self.__ability = ability

  def get_ability(self):
    return self.__ability

  def show_details(self):
    return f"{super().show_details()}\nHabilidade: {self.get_ability()}\n"

  def special_attack(self, target):
    damage = random.randint(self.get_level() * 5, self.get_level() * 8)
    target.receive_an_attack(damage)
    print(f"{self.get_name()} usou a habilidade especial {self.get_ability()} em {target.get_name()} e causou {damage} de dano!")


class Enemy(Character):
  def __init__(self, name, life, level, type):
    super().__init__(name, life, level)
    self.__type = type

  def get_type(self):
    return self.__type

  def show_details(self):
      return f"{super().show_details()}\nTipo: {self.get_type()}\n"

class Game:
  """ Class orquestradora do jogo """

  def __init__(self) -> None:
    self.hero =  Hero(name="Apólo", life=100, level=5, ability="Super Força")
    self.enemy = Enemy(name="Morcego", life=80, level=5, type="Voador")

  def init_battle(self):
    """ Fazer a gestão da batalha em turnos """
    print("Iniciando Batalha!")
    while self.hero.get_life() > 0 and self.enemy.get_life() > 0:
      print("\nDetalhes dos Personangens:")
      print(self.hero.show_details())
      print(self.enemy.show_details())

      input("Pressione Enter para atacar...")
      option = input("Escolha (1 - Ataque Normal, 2 - Ataque Especial): ")
      if option == "1":
        self.hero.attack(self.enemy)
      elif option == "2":
        self.hero.special_attack(self.enemy)
      else:
        print("Escolha inválida. Tente novamente")

      if self.enemy.get_life() > 0:
        # Inimigo ataca o heroi
        self.enemy.attack(self.hero)

    if self.hero.get_life() > 0:
      print("\nParabéns você venceu a batalha!")
    else:
      print("\nVocê foi derrotado!")





# Criar instância do jogo e iniciar batalha
game = Game()
game.init_battle()
    
