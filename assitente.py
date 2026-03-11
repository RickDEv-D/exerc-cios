print("Olá eu sou a Alexa! sua assisente virtual, em que posso te ajudar?");
comando = input("Digite o comando: ");

match comando:
    case "Tocar musica":
        print("Tocando música: https://open.spotify.com/intl-pt/track/2DREhftHdD8pRmNdSs6nyF?si=c7e7595791a44703");
    case "Abrir navegador":
        print("Abrindo navegador: https://www.google.com/");
    case _:
        print("Comando não reconhecido, tente novamente.");
