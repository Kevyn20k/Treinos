from time import sleep 
num1 = int(input('Primeiro valor: '))
num2 = int(input('Segundo valor: '))
opcao = 0
sleep(2)
while opcao != 5:
  print('''[1] Somar
[2] Mutiplicar
[3] Qual Número Maior
[4] Novos Números
[5] Sair do Programa''')
  sleep(0.7)
  opcao = int(input('>>>>> Qual sua opção? '))
  sleep(1.5)
  if opcao == 1:
    soma = num1 + num2
    print('A soma entre {} + {} = {}'.format(num1, num2, soma))
    sleep(2)
  elif opcao == 2:
    mutiplica = num1 * num2
    print('A mutiplicação entre {} x {} = {}'.format(num1, num2, mutiplica))
    sleep(2)
  elif opcao == 3:
    if num1 > num2:
      print('Entre {} e {} o {} é o maior'.format(num1, num2, num1))
      sleep(2)
    elif num2 > num1:
      print('Entre {} e {} o {} é o maior'.format(num2, num1, num2))
      sleep(2)
  elif opcao == 4:
    print('Informe os números novamente: ')
    num1 = int(input('Primeiro valor: '))
    num2 = int(input('Segundo valor: '))
    sleep(2)
  elif opcao == 5:
    print('Finalizando...')
    sleep(2.7)
  print('=-=' * 15)
print('Fim do Programa! Volte sempre!')