"""Maverick Rescem Mescouto"""

VERMELHO = 'V'
PRETO = 'P'


class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.pai = None
        self.cor = VERMELHO


class ArvoreRubroNegra:
    
    def __init__(self):
        self.NIL = No(None)
        self.NIL.cor = PRETO
        self.raiz = self.NIL
    
    def rotacao_esquerda(self, x):
        y = x.direita
        x.direita = y.esquerda
        if y.esquerda != self.NIL:
            y.esquerda.pai = x
        y.pai = x.pai
        if x.pai == None:
            self.raiz = y
        elif x == x.pai.esquerda:
            x.pai.esquerda = y
        else:
            x.pai.direita = y
        y.esquerda = x
        x.pai = y
    
    def rotacao_direita(self, x):
        y = x.esquerda
        x.esquerda = y.direita
        if y.direita != self.NIL:
            y.direita.pai = x
        y.pai = x.pai
        if x.pai == None:
            self.raiz = y
        elif x == x.pai.direita:
            x.pai.direita = y
        else:
            x.pai.esquerda = y
        y.direita = x
        x.pai = y
    
    # INSERIR
    def inserir(self, valor):
        novo = No(valor)
        novo.esquerda = self.NIL
        novo.direita = self.NIL
        
        pai = None
        atual = self.raiz
        
        while atual != self.NIL:
            pai = atual
            if novo.valor < atual.valor:
                atual = atual.esquerda
            elif novo.valor > atual.valor:
                atual = atual.direita
            else:
                return
        
        novo.pai = pai
        if pai == None:
            self.raiz = novo
        elif novo.valor < pai.valor:
            pai.esquerda = novo
        else:
            pai.direita = novo
        
        if novo.pai == None:
            novo.cor = PRETO
            return
        if novo.pai.pai == None:
            return
        
        self._corrigir_insercao(novo)
    
    def _corrigir_insercao(self, k):
        while k.pai.cor == VERMELHO:
            if k.pai == k.pai.pai.direita:
                tio = k.pai.pai.esquerda
                if tio.cor == VERMELHO:
                    tio.cor = PRETO
                    k.pai.cor = PRETO
                    k.pai.pai.cor = VERMELHO
                    k = k.pai.pai
                else:
                    if k == k.pai.esquerda:
                        k = k.pai
                        self.rotacao_direita(k)
                    k.pai.cor = PRETO
                    k.pai.pai.cor = VERMELHO
                    self.rotacao_esquerda(k.pai.pai)
            else:
                tio = k.pai.pai.direita
                if tio.cor == VERMELHO:
                    tio.cor = PRETO
                    k.pai.cor = PRETO
                    k.pai.pai.cor = VERMELHO
                    k = k.pai.pai
                else:
                    if k == k.pai.direita:
                        k = k.pai
                        self.rotacao_esquerda(k)
                    k.pai.cor = PRETO
                    k.pai.pai.cor = VERMELHO
                    self.rotacao_direita(k.pai.pai)
            if k == self.raiz:
                break
        self.raiz.cor = PRETO
    
    # REMOVER
    def remover(self, valor):
        z = self.NIL
        no = self.raiz
        
        while no != self.NIL:
            if no.valor == valor:
                z = no
            if no.valor <= valor:
                no = no.direita
            else:
                no = no.esquerda
        
        if z == self.NIL:
            return
        
        y = z
        y_cor = y.cor
        
        if z.esquerda == self.NIL:
            x = z.direita
            self._transplantar(z, z.direita)
        elif z.direita == self.NIL:
            x = z.esquerda
            self._transplantar(z, z.esquerda)
        else:
            y = self._get_menor(z.direita)
            y_cor = y.cor
            x = y.direita
            if y.pai == z:
                x.pai = y
            else:
                self._transplantar(y, y.direita)
                y.direita = z.direita
                y.direita.pai = y
            self._transplantar(z, y)
            y.esquerda = z.esquerda
            y.esquerda.pai = y
            y.cor = z.cor
        
        if y_cor == PRETO:
            self._corrigir_remocao(x)
    
    def _corrigir_remocao(self, x):
        while x != self.raiz and x.cor == PRETO:
            if x == x.pai.esquerda:
                s = x.pai.direita
                if s.cor == VERMELHO:
                    s.cor = PRETO
                    x.pai.cor = VERMELHO
                    self.rotacao_esquerda(x.pai)
                    s = x.pai.direita
                if s.esquerda.cor == PRETO and s.direita.cor == PRETO:
                    s.cor = VERMELHO
                    x = x.pai
                else:
                    if s.direita.cor == PRETO:
                        s.esquerda.cor = PRETO
                        s.cor = VERMELHO
                        self.rotacao_direita(s)
                        s = x.pai.direita
                    s.cor = x.pai.cor
                    x.pai.cor = PRETO
                    s.direita.cor = PRETO
                    self.rotacao_esquerda(x.pai)
                    x = self.raiz
            else:
                s = x.pai.esquerda
                if s.cor == VERMELHO:
                    s.cor = PRETO
                    x.pai.cor = VERMELHO
                    self.rotacao_direita(x.pai)
                    s = x.pai.esquerda
                if s.direita.cor == PRETO and s.esquerda.cor == PRETO:
                    s.cor = VERMELHO
                    x = x.pai
                else:
                    if s.esquerda.cor == PRETO:
                        s.direita.cor = PRETO
                        s.cor = VERMELHO
                        self.rotacao_esquerda(s)
                        s = x.pai.esquerda
                    s.cor = x.pai.cor
                    x.pai.cor = PRETO
                    s.esquerda.cor = PRETO
                    self.rotacao_direita(x.pai)
                    x = self.raiz
        x.cor = PRETO
    
    def _transplantar(self, u, v):
        if u.pai == None:
            self.raiz = v
        elif u == u.pai.esquerda:
            u.pai.esquerda = v
        else:
            u.pai.direita = v
        v.pai = u.pai
    
    def _get_menor(self, no):
        while no.esquerda != self.NIL:
            no = no.esquerda
        return no
    
    # PESQUISAR
    def pesquisar(self, valor):
        return self._pesquisar(self.raiz, valor)
    
    def _pesquisar(self, no, valor):
        if no == self.NIL:
            return False
        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._pesquisar(no.esquerda, valor)
        else:
            return self._pesquisar(no.direita, valor)
    
    # MOSTRAR
    def mostrar(self):
        if self.raiz == self.NIL:
            print("Árvore vazia!")
            return
        print("\n=== ÁRVORE RUBRO-NEGRA ===")
        self._mostrar(self.raiz, "", True)
    
    def _mostrar(self, no, prefixo, eh_direita):
        if no != self.NIL:
            cor = "🔴" if no.cor == VERMELHO else "⚫"
            print(prefixo + ("└── " if eh_direita else "├── ") + f"{no.valor} {cor}")
            if no.esquerda != self.NIL or no.direita != self.NIL:
                if no.esquerda != self.NIL:
                    self._mostrar(no.esquerda, prefixo + ("    " if eh_direita else "│   "), False)
                if no.direita != self.NIL:
                    self._mostrar(no.direita, prefixo + ("    " if eh_direita else "│   "), True)


def main():
    arvore = ArvoreRubroNegra()
    
    while True:
        print("\n" + "="*35)
        print("   ÁRVORE FL4MENGO")
        print("="*35)
        print("1. Inserir")
        print("2. Remover")
        print("3. Pesquisar")
        print("4. Mostrar")
        print("5. Sair")
        print("="*35)
        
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