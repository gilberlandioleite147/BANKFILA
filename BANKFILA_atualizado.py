# ============================================================
# PROJETO: BANKFILA
# Sistema de gerenciamento de atendimento bancário
# Estrutura central: Fila implementada manualmente com lista encadeada
# Disciplina: Estruturas de Dados
# ============================================================

class No:
    """Representa um cliente (um elemento) da fila."""

    def __init__(self, senha, nome):
        self.senha = senha
        self.nome = nome
        self.proximo = None


class FilaBanco:
    def __init__(self):
        # inicio aponta para o primeiro cliente; fim aponta para o último.
        self.inicio = None
        self.fim = None
        self.contador = 0
        self.proxima_senha = 1

    # Complexidade: O(1) - verifica diretamente o ponteiro inicio.
    def esta_vazia(self):
        return self.inicio is None

    # Complexidade: O(1) - insere diretamente pelo ponteiro fim.
    def adicionar_cliente(self, nome):
        if not nome.strip():
            return None

        novo = No(self.proxima_senha, nome.strip())

        if self.esta_vazia():
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo

        senha = self.proxima_senha
        self.proxima_senha += 1
        self.contador += 1
        return senha

    # Complexidade: O(1) - remove pelo inicio, sem percorrer a fila.
    def atender_proximo(self):
        if self.esta_vazia():
            return None

        cliente = self.inicio
        self.inicio = self.inicio.proximo
        self.contador -= 1

        if self.inicio is None:
            self.fim = None

        return (cliente.senha, cliente.nome)

    # Complexidade: O(n) no pior caso - pode percorrer todos os nós.
    def buscar_cliente(self, senha):
        atual = self.inicio

        while atual is not None:
            if atual.senha == senha:
                return (atual.senha, atual.nome)
            atual = atual.proximo

        return None

    # Complexidade: O(n) no pior caso - precisa localizar a senha.
    def cancelar_senha(self, senha):
        atual = self.inicio
        anterior = None

        while atual is not None:
            if atual.senha == senha:
                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo

                if atual == self.fim:
                    self.fim = anterior

                self.contador -= 1

                if self.inicio is None:
                    self.fim = None

                return True

            anterior = atual
            atual = atual.proximo

        return False

    # Complexidade: O(n) - visita todos os nós para montar a listagem.
    def listar_fila(self):
        clientes = []
        atual = self.inicio

        while atual is not None:
            clientes.append((atual.senha, atual.nome))
            atual = atual.proximo

        return clientes

    # Complexidade: O(1) - devolve um contador mantido nas operações.
    def quantidade_clientes(self):
        return self.contador


def menu():
    fila = FilaBanco()

    while True:
        print("\n========== BANKFILA ==========")
        print("1 - Cadastrar cliente")
        print("2 - Atender próximo cliente")
        print("3 - Buscar cliente")
        print("4 - Cancelar senha")
        print("5 - Listar fila")
        print("6 - Quantidade de clientes")
        print("0 - Sair")
        print("==============================")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite uma opção numérica válida!")
            continue

        if opcao == 1:
            nome = input("Nome do cliente: ")
            senha = fila.adicionar_cliente(nome)
            if senha is None:
                print("Nome inválido!")
            else:
                print(f"Cliente cadastrado! Senha: {senha}")

        elif opcao == 2:
            cliente = fila.atender_proximo()
            if cliente is None:
                print("Não existem clientes na fila.")
            else:
                print("\nCliente chamado:")
                print("Senha:", cliente[0])
                print("Nome:", cliente[1])

        elif opcao == 3:
            try:
                senha = int(input("Digite a senha para buscar: "))
                cliente = fila.buscar_cliente(senha)
                if cliente is None:
                    print("Cliente não encontrado!")
                else:
                    print("Cliente encontrado:")
                    print("Senha:", cliente[0])
                    print("Nome:", cliente[1])
            except ValueError:
                print("Digite uma senha numérica válida!")

        elif opcao == 4:
            try:
                senha = int(input("Digite a senha para cancelar: "))
                if fila.cancelar_senha(senha):
                    print("Senha cancelada com sucesso!")
                else:
                    print("Senha não encontrada!")
            except ValueError:
                print("Digite uma senha numérica válida!")

        elif opcao == 5:
            clientes = fila.listar_fila()
            if not clientes:
                print("A fila está vazia!")
            else:
                print("\n===== CLIENTES AGUARDANDO =====")
                for senha, nome in clientes:
                    print(f"Senha: {senha} | Cliente: {nome}")

        elif opcao == 6:
            print("Quantidade de clientes aguardando:",
                  fila.quantidade_clientes())

        elif opcao == 0:
            print("Sistema encerrado. Obrigado!")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()
