<h1> Sistema Bancário Orientado a Objetos em Python</h1>

<p>
Este projeto implementa um <b>sistema bancário simples</b> utilizando 
<b>Programação Orientada a Objetos (POO)</b> em Python.
A estrutura foi desenvolvida seguindo um <b>diagrama UML</b>, aplicando conceitos como 
<b>herança, abstração, encapsulamento e polimorfismo</b>.
</p>

<p>
O objetivo do projeto é simular operações básicas de um banco, como 
<b>depósitos, saques e registro de histórico de transações</b>.
</p>


<hr>

<h2>🏗 Estrutura do Projeto</h2>

<img src="img1.png" alt="Diagrama UML">

<h3>Classes principais</h3>

<table>
<tr>
<th>Classe</th>
<th>Responsabilidade</th>
</tr>

<tr>
<td>Cliente</td>
<td>Representa um cliente do banco</td>
</tr>

<tr>
<td>PessoaFisica</td>
<td>Tipo específico de cliente</td>
</tr>

<tr>
<td>Conta</td>
<td>Conta bancária básica</td>
</tr>

<tr>
<td>ContaCorrente</td>
<td>Conta com limite de saque</td>
</tr>

<tr>
<td>Transacao</td>
<td>Interface para operações bancárias</td>
</tr>

<tr>
<td>Depositar</td>
<td>Implementa depósitos</td>
</tr>

<tr>
<td>Sacar</td>
<td>Implementa saques</td>
</tr>

<tr>
<td>Historico</td>
<td>Armazena as transações realizadas</td>
</tr>
</table>

<hr>


<h2>▶ Exemplo de Uso</h2>

<pre>
usuario1 = PessoaFisica("Rua1", "Jorge", 123, "01-01-2000")

conta1 = ContaCorrente.nova_conta(usuario1, 123)

usuario1.adicionar_conta(conta1)

deposito = Depositar(100)
usuario1.realizar_transacao(conta1, deposito)

saque = Sacar(50)
usuario1.realizar_transacao(conta1, saque)

print("Saldo atual:", conta1.saldo)
</pre>

<h3>Saída esperada</h3>

<pre>
Depósito realizado!
Saque realizado!
Saldo atual: 50
</pre>

<hr>

<h2>🧾 Histórico de Transações</h2>

<p>Todas as operações são armazenadas na classe <code>Historico</code>.</p>

<pre>
print(len(conta1.historico.transacoes))
</pre>

<hr>

<h2>⚙ Requisitos</h2>

<ul>
<li>Python 3.8 ou superior</li>
</ul>

<p>Nenhuma biblioteca externa é necessária.</p>

<hr>

<h2>🎯 Objetivo Educacional</h2>

<p>
Este projeto foi desenvolvido para praticar 
<b>modelagem de sistemas com UML e implementação em Python</b>, 
reforçando conceitos essenciais de <b>Programação Orientada a Objetos, baseado no projeto do professor <a href="https://github.com/digitalinnovationone/trilha-python-dio/blob/main/01%20-%20Estrutura%20de%20dados/desafio.py">Guilherme Carvalho
</a></b>.
</p>

