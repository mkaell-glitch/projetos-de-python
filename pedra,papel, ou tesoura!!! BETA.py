import time
import random
import webbrowser
import playsound


print ("---> bem vindo ao pedra papel e tesoura! <---")
time.sleep(1)
tutorial = str(input("voce quer o tutorial?"))

if tutorial == str("sim"):
    print("pedra perde pra papel,papel perde pra tesoura, e tesoura perde pra pedra, escolha pedra papel ou tesoura, o jogo fara o mesmo.")
    time.sleep(2)

    escolha = str(input("escolha pedra,papel, ou tesoura:"))
    random = random.randint(1,3)
    strings = {
        1: "pedra",
        2: "papel",
        3: "tesoura"
    }
    if random == 1 and escolha == str("papel"):
        print ("voce ganhou! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if random == 2 and escolha == str("tesoura"):
        print ("voce ganhou! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if random == 3 and escolha == str("pedra"):
        print ("voce ganhou! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if random == 1 and escolha == str("pedra"):
        print("empate! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if random == 2 and escolha == str("papel"):
        print("empate! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if random == 3 and escolha == str("tesoura"):
        print("empate! eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
    if escolha not in ["pedra","papel","tesoura"]:
        print("opçao invalida, tente novamente!")
        time.sleep(2)
        exit()
    else:
        print("voce perdeu >:), eu escolhi {}".format(strings[random]))
        time.sleep(3)
        exit()
if tutorial == str("nao"):
    def repetir():
        print("ok, entao vamos começar :3")
    escolha1 = str(input("escolha pedra,papel, ou tesoura:"))
    random1 = random.randint(1,3)
    strings1 = {
        1: "pedra",
        2: "papel",
        3: "tesoura"
    }
    if random1 == 1 and escolha1 == str("papel"):
        print ("voce ganhou! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if random1 == 2 and escolha1 == str("tesoura"):
        print ("voce ganhou! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if random1 == 3 and escolha1 == str("pedra"):
        print ("voce ganhou! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if random1 == 1 and escolha1 == str("pedra"):
        print("empate! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if random1 == 2 and escolha1 == str("papel"):
        print("empate! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if random1 == 3 and escolha1 == str("tesoura"):
        print("empate! eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
    if escolha1 not in ["pedra","papel","tesoura"]:
        print("opçao invalida, tente novamente!")
        time.sleep(2)
        exit()
    else:
        print("voce perdeu >:), eu escolhi {}".format(strings1[random1]))
        time.sleep(3)
        exit()
if tutorial not in ["sim","nao"]:
        print ("SIM OU NAO MULA -_-")
        time.sleep(2)
        exit()
else:
    print("1 OU 2 >:(")
    time.sleep(1)
    exit()
