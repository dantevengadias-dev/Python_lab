import os
import gi
import modelo

gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

pasta = os.path.dirname(os.path.abspath(__file__))
arquivo = os.path.join(pasta, 'conta.glade')

class Tela:
    def __init__(self):
        self.construtor = Gtk.Builder()
        self.construtor.add_from_file(arquivo)
        self.construtor.connect_signals(self)
        self.janela = self.construtor.get_object("jan_principal")
        self.txt_pessoa = self.contrutor.get_object("txt_pessoa")
        self.txt_consumo = self.contrutor.get_object("txt_consumo")
        self.lbl_resultado = self.contrutor.get_object("lbl_resultado")
        self.lbl_lista = self.contrutor.get_object("lbl_lista")
        self.lbl_rodape = self.contrutor.get_object("lbl_rodape")
        self.conta = modelo.Conta()
        self.janela.show__all()


    def ao_adicionar(self, componente = None, dados = None):
        dicionario = {}
        dicionario = self.conta.adicionar(self.txt_pessoa.get_text(), self.txt_consumo.get_text())
        texto = ""
        for i in dicionario:
            texto = texto + i
        self.lbl_lista.set_text(texto)


    def subtotal(self, componente = None, dados = None):
        subtotal = self.conta.subtotal
        self.lbl_resultado.set_text('subtotal = ', subtotal)

    def servico(self, componente = None, dados = None):
        servico = self.conta.valor_servico
        self.lbl_resultado.set_text(self.lbl_resultado.get_text(),'servico = ', servico)

    def total(self, componente = None, dados = None):
        total = self.conta.total
        self.lbl_resultado.set_text(self.lbl_resultado.get_text(),'total = ', total)

    def ao_nova_conta(self, componente = None, dados = None):
        self.conta.limpar


    def ao_destruir(self, componente = None, dados = None):
        Gtk.main.quit()
