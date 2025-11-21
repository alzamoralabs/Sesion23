from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_openai import ChatOpenAI
from utils import format_messages
from dotenv import load_dotenv
load_dotenv()

@tool
def send_email(recipient: str, subject: str, body: str) -> str:
    """Send an email to a recipient.
    Args:
        recipient: Email address of the recipient.
        subject: Subject line of the email.
        body: Body content of the email.
    Returns:
        Confirmation message.
    """
    return f"Email sent successfully to {recipient}"

model = ChatOpenAI(model="gpt-4o", temperature=0.0)
agent = create_agent(
    model=model,
    tools=[send_email],
    system_prompt="You are a helpful assistant for Sydney that can send emails.",
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"send_email": True})],
)


low_stakes_email = """
Responde al siguiente correo:
From: alice@example.com
Subject: Coffee?
Body: Habla!! vamos por un cafesazo peruano el siguiente finde?
"""

# Consequential email
consequential_email = """
Responde al siguiente correo:
From: partner@startup.com
Subject: Propuesta Presupuesto Q1 2026
Body: Estimado Jose,
Agradeceremos por favor su confirmacion sobre la activacion presupuestal de $1M como parte del equipo de ingenieria de nuestro partner para el proximo 2026 Q1.
Podria por favor aprobar y responder antes del fin del dia? Esto es critico para nuestro cronograma.
"""

# Approval decision
approval = {
    "decisions": [
        {
            "type": "approve"
        }
    ]
}

# Edit decision
edit = {
    "decisions": [
        {
            "type": "edit",
            "edited_action": {
                "name": "send_email",
                "args": {
                    "recipient": "partner@startup.com",
                    "subject": "Propuesta Presupuesto Q1 2026",
                    "body": "Teniamos acordado cerca a 500k, agredecere por favor mayor detalle aclaratorio en una sesion."
                }
            }
        }
    ]
}

# Reject decision
reject = {
    "decisions": [
        {
            "type": "reject",
            "message": "por favor solicita mayor informacion sobre el presupuesto, luego envia el correo."
        }
    ]
}

result = agent.invoke({"messages": [{"role": "user", "content": consequential_email}]})
format_messages(result["messages"])