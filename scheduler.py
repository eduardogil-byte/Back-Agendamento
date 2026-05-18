from datetime import datetime, timedelta, timezone
from database import supabase
from whatsapp import enviar_whatsapp


def verificar_agendamentos():
    agora = datetime.now(timezone.utc)
    daqui_uma_hora = agora + timedelta(hours=1)

    resposta = (
        supabase
        .table("agendamentos")
        .select("*")
        .eq("aviso_enviado", False)
        .gte("data_hora", agora.isoformat())
        .lte("data_hora", daqui_uma_hora.isoformat())
        .execute()
    )

    agendamentos = resposta.data

    print(f"Verificando agendamentos... encontrados: {len(agendamentos)}")

    for item in agendamentos:
        try:
            sid = enviar_whatsapp(
                telefone=item["telefone"],
                compromisso=item["compromisso"],
                data_hora=item["data_hora"]
            )

            supabase.table("agendamentos").update({
                "aviso_enviado": True
            }).eq("id", item["id"]).execute()

            print(f"Aviso enviado para {item['telefone']}. SID: {sid}")

        except Exception as erro:
            print("Erro ao enviar WhatsApp:")
            print(erro)