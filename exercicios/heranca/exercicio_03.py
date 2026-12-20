class Notificacao:
    def __init__(self, destinatario, mensagem):
        self.destinatario = destinatario
        self.mensagem = mensagem

    def enviar(self):
        print(
            f"Destinatário: {self.destinatario}\n"
            f"Mensagem: {self.mensagem}\n"
            f"Enviando notificação para {self.destinatario}...\n")

class NotificacaoEmail(Notificacao):
    def __init__(self, destinatario, mensagem, assunto):
        super().__init__(destinatario, mensagem)
        self.assunto = assunto

    def enviar(self):
        super().enviar()
        print(f"Assunto: {self.assunto}")

class NotificacaoSMS(Notificacao):
    def __init__(self, destinatario, mensagem, numero_telefone):
        super().__init__(destinatario, mensagem)
        self.numero_telefone = numero_telefone

    def enviar(self):
        super().enviar()
        print(f"Número de telefone: {self.numero_telefone}")

generica = Notificacao("OpenAI", "Oi, gostaria de trabalhar com vocês!")
email = NotificacaoEmail("OpenAI", "Oi, gostaria de trabalhar com vocês!", "Estágio BackEnd Developer")
sms = NotificacaoSMS("OpenAI", "Oi, gostaria de trabalhar com vocês!", 11988769008)

notificacao = [generica, email, sms]

for item in notificacao:
    item.enviar()