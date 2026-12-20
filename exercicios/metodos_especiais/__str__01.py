class Aluno:
    def __init__(self, nome, curso):
        self.nome = nome 
        self.curso = curso

    def __str__(self):
        return f"Aluno: {self.nome} | Curso: {self.curso}"

aluno1 = Aluno("Cellbit", "Robótica")

print(aluno1)