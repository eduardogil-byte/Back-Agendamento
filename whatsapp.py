import os
from datetime import datetime
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM")

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)


def enviar_whatsapp(telefone: str, compromisso: str, data_hora: str):
    data = datetime.fromisoformat(data_hora.replace("Z", "+00:00"))

    horario_formatado = data.strftime("%d/%m/%Y às %H:%M")

    texto = (
        f"Olá! Este é um lembrete do seu compromisso: "
        f"{compromisso}, marcado para {horario_formatado}."
    )

    mensagem = client.messages.create(
        from_=TWILIO_WHATSAPP_FROM,
        body=texto,
        to=f"whatsapp:+{telefone}"
    )

    return mensagem.sid