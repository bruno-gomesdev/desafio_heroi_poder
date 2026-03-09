class HeroPower:

    def hero_data(self):
        self.name = input("Qual é o seu nome? ")
        self.age = input("Digite a sua idade: ")
        self.type = input("""
========== Digite o tipo de Herói ==========
Escolha entre:
- Guerreiro
- Mago
- Monge
- Ninja
""")

    def attack(self):
        if self.type.lower() == "guerreiro":
            attack = "espada"
        elif self.type.lower() == "mago":
            attack = "magia"
        elif self.type.lower() == "monge":
            attack = "artes marciais"
        elif self.type.lower() == "ninja":
            attack = "shuriken"
        else:
            attack = "ataque desconhecido"

        print(f"{self.type} atacou usando {attack}")


hero = HeroPower()
hero.hero_data()
hero.attack()