from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
from pydantic import BaseModel
from database import supabase
from scheduler import verificar_agendamentos

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # depois podemos trocar para o endereço do frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Agendamento(BaseModel):
    compromisso: str
    telefone: str
    data_hora: str


@app.on_event("startup")
def iniciar_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(verificar_agendamentos, "interval", seconds=40)
    scheduler.start()


@app.get("/")
def home():
    return {"mensagem": "API de agendamento funcionando"}


@app.post("/agendamentos")
def criar_agendamento(agendamento: Agendamento):
    novo_agendamento = {
        "compromisso": agendamento.compromisso,
        "telefone": agendamento.telefone,
        "data_hora": agendamento.data_hora,
        "aviso_enviado": False,
    }

    resposta = (
        supabase
        .table("agendamentos")
        .insert(novo_agendamento)
        .execute()
    )

    return {
        "mensagem": "Agendamento criado com sucesso",
        "agendamento": resposta.data[0]
    }


@app.get("/agendamentos")
def listar_agendamentos():
    resposta = (
        supabase
        .table("agendamentos")
        .select("*")
        .order("data_hora", desc=False)
        .execute()
    )

    return resposta.data