# Validação de Acesso a um Sistema Interno
# Peça o cargo e o turno do funcionário.
# Apenas administradores que trabalham no turno da manhã podem acessar o painel de controle.
# Use operadores lógicos para validar.
# Use operadores lógicos para validar.
função= input("Insira seu cargo:")
turno= input("Insira seu turno:")
if função == ("administrador"):
    if turno == ("manhã"):
        print ("Acesso liberado")
else: print("Acesso negado")