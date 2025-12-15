"""Maverick Rescem Mescouto"""

class No:
    """Representa um nó da árvore AVL"""
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1


class ArvoreAVL:
    """Implementação de uma Árvore AVL"""
    
    def __init__(self):
        self.raiz = None
    
    # Funções auxiliares
    def get_altura(self, no):
        if not no:
            return 0
        return no.altura
    
    def get_balanceamento(self, no):
        if not no:
            return 0
        return self.get_altura(no.esquerda) - self.get_altura(no.direita)
    
    def rotacao_direita(self, y):
        x = y.esquerda
        T2 = x.direita
        x.direita = y
        y.esquerda = T2
        y.altura = 1 + max(self.get_altura(y.esquerda), self.get_altura(y.direita))
        x.altura = 1 + max(self.get_altura(x.esquerda), self.get_altura(x.direita))
        return x
    
    def rotacao_esquerda(self, x):
        y = x.direita
        T2 = y.esquerda
        y.esquerda = x
        x.direita = T2
        x.altura = 1 + max(self.get_altura(x.esquerda), self.get_altura(x.direita))
        y.altura = 1 + max(self.get_altura(y.esquerda), self.get_altura(y.direita))
        return y
    
    # 1. INSERIR
    def inserir(self, valor):
        self.raiz = self._inserir(self.raiz, valor)
    
    def _inserir(self, no, valor):
        # Inserção normal
        if not no:
            return No(valor)
        
        if valor < no.valor:
            no.esquerda = self._inserir(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._inserir(no.direita, valor)
        else:
            return no  # Valor duplicado
        
        # Atualiza altura
        no.altura = 1 + max(self.get_altura(no.esquerda), self.get_altura(no.direita))
        
        # Balanceamento
        bal = self.get_balanceamento(no)
        
        # Caso Esquerda-Esquerda
        if bal > 1 and valor < no.esquerda.valor:
            return self.rotacao_direita(no)
        
        # Caso Direita-Direita
        if bal < -1 and valor > no.direita.valor:
            return self.rotacao_esquerda(no)
        
        # Caso Esquerda-Direita
        if bal > 1 and valor > no.esquerda.valor:
            no.esquerda = self.rotacao_esquerda(no.esquerda)
            return self.rotacao_direita(no)
        
        # Caso Direita-Esquerda
        if bal < -1 and valor < no.direita.valor:
            no.direita = self.rotacao_direita(no.direita)
            return self.rotacao_esquerda(no)
        
        return no
    
    # 2. REMOVER
    def remover(self, valor):
        self.raiz = self._remover(self.raiz, valor)
    
    def _remover(self, no, valor):
        # Remoção normal
        if not no:
            return no
        
        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover(no.direita, valor)
        else:
            # Nó com um filho ou nenhum
            if not no.esquerda:
                return no.direita
            elif not no.direita:
                return no.esquerda
            
            # Nó com dois filhos
            temp = self._get_menor(no.direita)
            no.valor = temp.valor
            no.direita = self._remover(no.direita, temp.valor)
        
        # Atualiza altura
        no.altura = 1 + max(self.get_altura(no.esquerda), self.get_altura(no.direita))
        
        # Balanceamento
        bal = self.get_balanceamento(no)
        
        # Caso Esquerda-Esquerda
        if bal > 1 and self.get_balanceamento(no.esquerda) >= 0:
            return self.rotacao_direita(no)
        
        # Caso Esquerda-Direita
        if bal > 1 and self.get_balanceamento(no.esquerda) < 0:
            no.esquerda = self.rotacao_esquerda(no.esquerda)
            return self.rotacao_direita(no)
        
        # Caso Direita-Direita
        if bal < -1 and self.get_balanceamento(no.direita) <= 0:
            return self.rotacao_esquerda(no)
        
        # Caso Direita-Esquerda
        if bal < -1 and self.get_balanceamento(no.direita) > 0:
            no.direita = self.rotacao_direita(no.direita)
            return self.rotacao_esquerda(no)
        
        return no
    
    def _get_menor(self, no):
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual
    
    # 3. PESQUISAR
    def pesquisar(self, valor):
        return self._pesquisar(self.raiz, valor)
    
    def _pesquisar(self, no, valor):
        if not no:
            return False
        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._pesquisar(no.esquerda, valor)
        else:
            return self._pesquisar(no.direita, valor)
    
    # 4. MOSTRAR ÁRVORE
    def mostrar(self):
        if not self.raiz:
            print("Árvore vazia!")
            return
        print("\n=== ÁRVORE AVL ===")
        self._mostrar(self.raiz, "", True)
    
    def _mostrar(self, no, prefixo, eh_direita):
        if no:
            print(prefixo + ("└── " if eh_direita else "├── ") + str(no.valor))
            if no.esquerda or no.direita:
                if no.esquerda:
                    self._mostrar(no.esquerda, prefixo + ("    " if eh_direita else "│   "), False)
                if no.direita:
                    self._mostrar(no.direita, prefixo + ("    " if eh_direita else "│   "), True)


#  MENU 

def main():
    arvore = ArvoreAVL()
    
    while True:
        print("\n" + "="*30)
        print("   ÁRVORE AVL")
        print("="*30)
        print("1. Inserir")
        print("2. Remover")
        print("3. Pesquisar")
        print("4. Mostrar")
        print("5. Sair")
        print("="*30)
        
        opcao = input("Opção: ")
        
        if opcao == "1":
            valor = int(input("Valor: "))
            arvore.inserir(valor)
            print(f"{valor} inserido!")
        
        elif opcao == "2":
            valor = int(input("Valor: "))
            arvore.remover(valor)
            print(f"{valor} removido!")
        
        elif opcao == "3":
            valor = int(input("Valor: "))
            if arvore.pesquisar(valor):
                print(f"{valor} encontrado :) !")
            else:
                print(f"{valor} não encontrado :( !")
        
        elif opcao == "4":
            arvore.mostrar()
        
        elif opcao == "5":
            print("Até !")
            break


if __name__ == "__main__":
    main()